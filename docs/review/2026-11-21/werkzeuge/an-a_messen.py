#!/usr/bin/env python3
"""Review 21.11.2026, Prüfer an-a: Ablauf jeder Figuren-Animation an den Bögen messen (nur lesend).

Je Animation (game/daten/figuren/*.json, Bilder aus game/grafik/figuren/*.png):
  Vollständigkeit   leere Bilder, im Bogen doppelt gespeicherte Bilder, Rand berührt (abgeschnitten?),
                    Magenta-Reste, halbdurchsichtige Pixel
  Schritte          Bildabstand zwischen aufeinanderfolgenden Bildern der Abspielfolge (Anteil geänderter
                    Pixel an der Figurfläche): Mittel, größter Schritt, Verhältnis größter/mittlerer
                    (Ruck), Schleifennaht (letztes→erstes gegen den Median der übrigen)
  Lage und Größe    Fußlinie, Höhe, Breite, Schwerpunkt je Bild: Schwankung in px und %
  Übergänge         erstes und letztes Bild gegen den Stand (bestes Bild aus idle bzw. stehen):
                    Bildabstand, Fußlinie, Höhe, seitlicher Versatz
  Bewegte Fläche    Anteil der Figur, der sich überhaupt ändert (steif?), Lage der geänderten Fläche
                    (Kopf/Mitte/Beine), Flimmern (Pixel, die für genau ein Bild umspringen)
  Farben            neue Farben gegen den Stand, mittlere Farbe und Helligkeit gegen den Stand und
                    innerhalb der Folge
  Blickrichtung     passt das Bild besser zum gespiegelten Stand als zum Stand? (Verdacht)
  Gang              Weg der Standfüße je Zyklus (Schrittweg), Tempo ohne Rutschen in px/s
Dazu Dubletten: gleiche oder fast gleiche Bildfolgen unter zwei Namen (Hash und Bildabstand).

Ausgabe nach belege/an-a/: messwerte.csv, messwerte_bilder.csv, dubletten.csv, gaenge.csv, reden.csv
Aufruf: python3 docs/review/2026-11-21/werkzeuge/an-a_messen.py
"""
import csv
import hashlib
import importlib.util
import statistics
from pathlib import Path

import numpy as np

_s = importlib.util.spec_from_file_location("ana", Path(__file__).with_name("an-a_gemeinsam.py"))
ana = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ana)

ZIEL = ana.ZIEL
FIG = ana.figuren()
FARBSCHWELLE = 24      # größter Kanalunterschied, ab dem ein Pixel als geändert zählt

_cache = {}


def arr(fig, nr):
    k = (fig, nr)
    if k not in _cache:
        a = np.asarray(ana.bild(fig, nr), dtype=np.int16)
        _cache[k] = (a[..., :3], a[..., 3] > ana.ALPHA)
    return _cache[k]


def kasten(m):
    ys, xs = np.where(m)
    if len(xs) == 0:
        return None
    return int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1


def geaendert(a, b):
    """Maske der Pixel, die sich zwischen zwei Bildern (rgb, maske) ändern."""
    (ra, ma), (rb, mb) = a, b
    beide = ma & mb
    return (ma ^ mb) | (beide & (np.abs(ra - rb).max(axis=2) > FARBSCHWELLE))


def abstand(a, b):
    """Anteil geänderter Pixel an der mittleren Figurfläche (0..2)."""
    fl = (a[1].sum() + b[1].sum()) / 2.0
    return float(geaendert(a, b).sum() / fl) if fl else 0.0


def verschoben(x, dx, dy):
    rgb, m = x
    r2 = np.zeros_like(rgb)
    m2 = np.zeros_like(m)
    h, w = m.shape
    xs0, xs1 = max(0, dx), min(w, w + dx)
    ys0, ys1 = max(0, dy), min(h, h + dy)
    r2[ys0:ys1, xs0:xs1] = rgb[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    m2[ys0:ys1, xs0:xs1] = m[ys0 - dy:ys1 - dy, xs0 - dx:xs1 - dx]
    return r2, m2


def bester_versatz(a, b, weite=4):
    """Kleinster Bildabstand, wenn b um bis zu ±weite px verschoben wird: (abstand, dx, dy)."""
    best = (abstand(a, b), 0, 0)
    for dy in range(-weite, weite + 1):
        for dx in range(-weite, weite + 1):
            if dx == 0 and dy == 0:
                continue
            d = abstand(a, verschoben(b, dx, dy))
            if d < best[0] - 1e-9:
                best = (d, dx, dy)
    return best


def schwerpunkt(m):
    ys, xs = np.where(m)
    return (float(xs.mean()), float(ys.mean())) if len(xs) else (0.0, 0.0)


def iou_zentriert(ma, mb):
    """Überdeckung zweier Masken nach Ausrichten am Schwerpunkt (x) und an der Fußlinie (y)."""
    ka, kb = kasten(ma), kasten(mb)
    if not ka or not kb:
        return 0.0
    dx = int(round(schwerpunkt(ma)[0] - schwerpunkt(mb)[0]))
    dy = ka[3] - kb[3]
    _, mb2 = verschoben((np.zeros(mb.shape + (3,), dtype=np.int16), mb), dx, dy)
    u = (ma | mb2).sum()
    return float((ma & mb2).sum() / u) if u else 0.0


def fuss_gruppen(m, fuss, band):
    """Zusammenhängende Spalten-Gruppen im Bodenband (Füße am Boden): Liste (x0, x1)."""
    sp = m[max(0, fuss - band):fuss, :].any(axis=0)
    out, start = [], None
    for x, v in enumerate(sp):
        if v and start is None:
            start = x
        if not v and start is not None:
            out.append((start, x - 1))
            start = None
    if start is not None:
        out.append((start, len(sp) - 1))
    return out


def schrittweg(fig, a, fuss, hoehe):
    """Weg, den am Boden stehende Füße je Zyklus nach hinten wandern (Bögen schauen nach rechts).
    Je Bildwechsel: größte Rückwärtsbewegung der Hinterkante einer Fußgruppe, die in beiden Bildern am
    Boden ist (Zuordnung über die nächstliegende Gruppe, höchstens ein Viertel der Figurhöhe entfernt)."""
    f = ana.folge(a)
    band = max(2, int(round(hoehe * 0.035)))
    gr = [fuss_gruppen(arr(fig, a["von"] + i)[1], fuss, band) for i in f]
    weg, n_ok = 0.0, 0
    schritte = []
    for i in range(len(f)):
        g0, g1 = gr[i], gr[(i + 1) % len(f)]
        best = 0.0
        for (a0, a1) in g0:
            c0 = (a0 + a1) / 2.0
            kand = [(abs((b0 + b1) / 2.0 - c0), b0, b1) for (b0, b1) in g1]
            if not kand:
                continue
            d, b0, b1 = min(kand)
            if d > hoehe * 0.25:
                continue
            rueck = max(a0 - b0, a1 - b1)      # nach links = nach hinten
            if rueck > best:
                best = float(rueck)
        schritte.append(best)
        if best > 0:
            n_ok += 1
        weg += best
    return weg, n_ok, schritte


def main():
    ZIEL.mkdir(parents=True, exist_ok=True)
    zeilen, bilder_zeilen, reden, gaenge = [], [], [], []
    dub_index = {}      # Hash der Bildfolge -> (fig, name)
    dubletten = []
    for fig, d in sorted(FIG.items()):
        w, h = d["bild"]
        anims = d["animationen"]
        # Stand-Bezug: alle Bilder aus idle und stehen
        bezug = []
        for n in ("idle", "stehen"):
            if n in anims:
                bezug += [anims[n]["von"] + i for i in range(anims[n]["bilder"])]
        stand = arr(fig, anims["idle"]["von"]) if "idle" in anims else None
        k_stand = kasten(stand[1]) if stand is not None else None
        stand_h = (k_stand[3] - k_stand[1]) if k_stand else h
        stand_farben = set()
        stand_mittel = None
        if stand is not None and stand[1].any():
            px = stand[0][stand[1]]
            stand_farben = set(map(tuple, np.unique(px // 8, axis=0).tolist()))
            stand_mittel = px.mean(axis=0)
        hash_je_bild = {}
        for name, a in anims.items():
            von, n = int(a["von"]), int(a["bilder"])
            f = ana.folge(a)
            fr = [arr(fig, von + i) for i in range(n)]
            ks = [kasten(x[1]) for x in fr]
            leer = sum(1 for k in ks if k is None)
            flaeche = [int(x[1].sum()) for x in fr]
            hs = []
            for i, x in enumerate(fr):
                hsh = hashlib.md5(np.dstack([x[0], x[1][..., None].astype(np.int16)]).tobytes()).hexdigest()
                hs.append(hsh)
                hash_je_bild.setdefault(hsh, []).append((name, i))
            doppelt_im_bogen = n - len(set(hs))
            gut = [k for k in ks if k]
            if not gut:
                zeilen.append(dict(figur=fig, animation=name, bilder=n, leer=leer, flags="LEER"))
                continue
            fuss = [k[3] for k in gut]
            oben = [k[1] for k in gut]
            hoehe = [k[3] - k[1] for k in gut]
            breite = [k[2] - k[0] for k in gut]
            cx = [schwerpunkt(x[1])[0] for x, k in zip(fr, ks) if k]
            rand = sum(1 for k in gut if k[0] == 0 or k[2] == w or k[1] == 0)
            magenta = int(sum(((x[0][..., 0] > 170) & (x[0][..., 2] > 150) & (x[0][..., 1] < 110) & x[1]).sum() for x in fr))
            halb = 0
            for i in range(n):
                al = np.asarray(ana.bild(fig, von + i))[..., 3]
                halb += int(((al > 0) & (al < 255)).sum())
            # Schritte der Abspielfolge (nur Wechsel zwischen verschiedenen Bildern)
            paare = [(f[i], f[i + 1]) for i in range(len(f) - 1) if f[i] != f[i + 1]]
            schritte = [abstand(fr[p], fr[q]) for p, q in paare]
            schleife = bool(a.get("schleife", True))
            naht = abstand(fr[f[-1]], fr[f[0]]) if schleife and f[-1] != f[0] else 0.0
            alle = schritte + ([naht] if schleife and f[-1] != f[0] else [])
            mittel = statistics.mean(alle) if alle else 0.0
            med = statistics.median(schritte) if schritte else 0.0
            ruck = (max(alle) / statistics.median(alle)) if len(alle) >= 3 and statistics.median(alle) > 0 else 0.0
            ruck_bild = ""
            if alle:
                i_max = alle.index(max(alle))
                ruck_bild = "Naht" if i_max >= len(paare) else f"{paare[i_max][0]}→{paare[i_max][1]}"
            naht_faktor = (naht / med) if med > 0 and naht > 0 else 0.0
            # Haltezeiten: längstes Halten eines Bildes in der Folge
            halten, lauf = 1, 1
            for i in range(1, len(f)):
                lauf = lauf + 1 if f[i] == f[i - 1] else 1
                halten = max(halten, lauf)
            # bewegte Fläche, Lage, Flimmern
            bewegt = np.zeros((h, w), dtype=bool)
            for p, q in paare + ([(f[-1], f[0])] if schleife and f[-1] != f[0] else []):
                bewegt |= geaendert(fr[p], fr[q])
            mittl_flaeche = statistics.mean(flaeche) or 1
            bewegt_anteil = float(bewegt.sum() / mittl_flaeche)
            kb = kasten(bewegt)
            lage = ""
            if kb and gut:
                y0g, y1g = min(oben), max(fuss)
                rel0 = (kb[1] - y0g) / max(1, y1g - y0g)
                rel1 = (kb[3] - y0g) / max(1, y1g - y0g)
                lage = f"{rel0:.2f}-{rel1:.2f}"
            flip = 0
            if len(f) >= 3:
                zyk = f + (f[:2] if schleife else [])
                for i in range(1, len(zyk) - 1):
                    p, q, r = zyk[i - 1], zyk[i], zyk[i + 1]
                    if p == q or q == r or p == r:
                        if p == r and p != q:
                            pass        # gewolltes Hin und Zurück über die Folge: nicht zählen
                        continue
                    gleich_aussen = ~geaendert(fr[p], fr[r])
                    flip += int((gleich_aussen & geaendert(fr[p], fr[q]) & (fr[p][1] | fr[q][1])).sum())
                flip = flip / max(1, len(zyk) - 2) / mittl_flaeche
            # gegen den Stand
            ein = aus_ = (0.0, 0, 0)
            fuss_stand = hoehe_abw = cx_abw = 0.0
            spiegel = 0.0
            if stand is not None and name not in ("idle",):
                erst, letzt = fr[f[0]], fr[f[-1]]
                kandidaten = [arr(fig, b) for b in bezug]
                ein = min((bester_versatz(s, erst, 3) for s in kandidaten), key=lambda t: t[0])
                aus_ = min((bester_versatz(s, letzt, 3) for s in kandidaten), key=lambda t: t[0]) if f[-1] != f[0] else ein
                fuss_stand = max(fuss) - k_stand[3]
                hoehe_abw = max((abs(x - stand_h) for x in hoehe)) / stand_h * 100.0
                cx_abw = cx[f[0] if f[0] < len(cx) else 0] - schwerpunkt(stand[1])[0]
                mitte = fr[f[len(f) // 2]]
                gesp = stand[1][:, ::-1]
                spiegel = max(iou_zentriert(erst[1], gesp) - iou_zentriert(erst[1], stand[1]),
                              iou_zentriert(mitte[1], gesp) - iou_zentriert(mitte[1], stand[1]))
            # Farben
            neu_anteil = farb_d = hell_spanne = hell_d = 0.0
            px_alle = np.concatenate([x[0][x[1]] for x in fr if x[1].any()])
            if stand_mittel is not None and name != "idle":
                q = px_alle // 8
                einzig, zahl = np.unique(q, axis=0, return_counts=True)
                neu = sum(int(c) for e, c in zip(map(tuple, einzig.tolist()), zahl) if e not in stand_farben)
                neu_anteil = neu / len(px_alle)
                farb_d = float(np.abs(px_alle.mean(axis=0) - stand_mittel).max())
                hell_d = float(px_alle.mean() - stand_mittel.mean())
            helle = [float(x[0][x[1]].mean()) for x in fr if x[1].any()]
            hell_spanne = max(helle) - min(helle) if helle else 0.0

            art_ = ana.art(fig, name, a)
            z = dict(
                abschnitt=ana.abschnitt(fig), figur=fig, animation=name, art=art_, bilder=n, schritte=len(f), ms=a["ms"],
                dauer_s=round(len(f) * a["ms"] / 1000.0, 2), schleife="ja" if schleife else "nein",
                leer=leer, doppelt_im_bogen=doppelt_im_bogen, rand=rand, magenta=magenta, halbdurchsichtig=halb,
                schritt_mittel=round(mittel * 100, 1), schritt_max=round(max(alle) * 100, 1) if alle else 0,
                ruck=round(ruck, 2), ruck_bild=ruck_bild, naht=round(naht * 100, 1), naht_faktor=round(naht_faktor, 2),
                halten_max_ms=halten * a["ms"],
                fuss_min=min(fuss), fuss_max=max(fuss), fuss_schwank=max(fuss) - min(fuss),
                hoehe_min=min(hoehe), hoehe_max=max(hoehe), hoehe_schwank_pct=round((max(hoehe) - min(hoehe)) / max(hoehe) * 100, 1),
                breite_min=min(breite), breite_max=max(breite), cx_schwank=round(max(cx) - min(cx), 1),
                stand_fuss_diff=fuss_stand, stand_hoehe_abw_pct=round(hoehe_abw, 1), stand_cx_abw=round(cx_abw, 1),
                einstieg=round(ein[0] * 100, 1), einstieg_dx=ein[1], einstieg_dy=ein[2],
                ausstieg=round(aus_[0] * 100, 1), ausstieg_dx=aus_[1], ausstieg_dy=aus_[2],
                bewegt_pct=round(bewegt_anteil * 100, 1), bewegt_lage=lage, flimmer_pct=round(flip * 100, 2),
                farben_neu_pct=round(neu_anteil * 100, 1), farbe_d=round(farb_d, 1), hell_d=round(hell_d, 1),
                hell_spanne=round(hell_spanne, 1), spiegel_verdacht=round(spiegel, 2))
            zeilen.append(z)
            for i, k in enumerate(ks):
                if k:
                    bilder_zeilen.append([fig, name, i, von + i, k[0], k[1], k[2], k[3], k[3] - k[1], k[2] - k[0],
                                          round(schwerpunkt(fr[i][1])[0], 1), flaeche[i]])
            # Reden: was ändert sich?
            if art_ == "Reden" or name == "talk":
                px_je = [int(geaendert(fr[p], fr[q]).sum()) for p, q in paare]
                reden.append(dict(figur=fig, animation=name, bilder=n, ms=a["ms"],
                                  geaendert_px_mittel=round(statistics.mean(px_je), 0) if px_je else 0,
                                  geaendert_px_max=max(px_je) if px_je else 0,
                                  flaeche=int(mittl_flaeche), bewegt_pct=z["bewegt_pct"],
                                  kasten_bewegt="%s" % (kb,), lage=lage,
                                  kasten_hoehe_pct=round((kb[3] - kb[1]) / max(1, stand_h) * 100, 0) if kb else 0,
                                  einstieg=z["einstieg"], stand_hoehe_abw_pct=z["stand_hoehe_abw_pct"]))
            # Gang
            if art_ == "Gang/Fortbewegung" and n >= 3:
                weg, n_ok, sch = schrittweg(fig, a, max(fuss), stand_h)
                zyklus = len(f) * a["ms"] / 1000.0
                gaenge.append(dict(figur=fig, animation=name, bilder=n, ms=a["ms"], zyklus_s=round(zyklus, 2),
                                   schrittweg_px=round(weg, 0), wechsel_mit_bodenkontakt=n_ok,
                                   tempo_ohne_rutschen=round(weg / zyklus, 0) if zyklus else 0,
                                   fuss_schwank=z["fuss_schwank"], hoehe_schwank_pct=z["hoehe_schwank_pct"],
                                   cx_schwank=z["cx_schwank"], schritt_folgen=" ".join(str(int(s)) for s in sch)))
            # Dubletten über Namen hinweg (ganze Folge)
            schl = (fig, tuple(hs))
            folgen_hash = hashlib.md5(("|".join(hs)).encode()).hexdigest()
            if (fig, folgen_hash) in dub_index:
                dubletten.append([fig, dub_index[(fig, folgen_hash)], name, "pixelgleich (ganze Folge)", n, 0])
            else:
                dub_index[(fig, folgen_hash)] = name
        # fast gleiche Folgen (gleiche Bildzahl, mittlerer Bildabstand < 3 %) und geteilte Einzelbilder
        namen = list(anims)
        for i in range(len(namen)):
            for j in range(i + 1, len(namen)):
                a1, a2 = anims[namen[i]], anims[namen[j]]
                if a1["bilder"] != a2["bilder"] or a1["bilder"] < 2:
                    continue
                ds = [abstand(arr(fig, a1["von"] + k), arr(fig, a2["von"] + k)) for k in range(a1["bilder"])]
                m = statistics.mean(ds)
                if 0 < m < 0.03:
                    dubletten.append([fig, namen[i], namen[j], "fast gleich", a1["bilder"], round(m * 100, 2)])
        mehrfach = sum(len(v) - 1 for v in hash_je_bild.values() if len(v) > 1)
        if mehrfach:
            dubletten.append([fig, "(alle)", "(alle)", "pixelgleiche Einzelbilder im Bogen", mehrfach, 0])

    felder = list(max(zeilen, key=len).keys())
    with open(ZIEL / "messwerte.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=felder, extrasaction="ignore")
        wr.writeheader()
        wr.writerows(zeilen)
    with open(ZIEL / "messwerte_bilder.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["figur", "animation", "bild", "sheet_nr", "x0", "y0", "x1", "y1", "hoehe", "breite", "cx", "flaeche"])
        wr.writerows(bilder_zeilen)
    for name, daten in (("reden.csv", reden), ("gaenge.csv", gaenge)):
        with open(ZIEL / name, "w", newline="", encoding="utf-8") as fh:
            wr = csv.DictWriter(fh, fieldnames=list(daten[0].keys()))
            wr.writeheader()
            wr.writerows(daten)
    with open(ZIEL / "dubletten.csv", "w", newline="", encoding="utf-8") as fh:
        wr = csv.writer(fh)
        wr.writerow(["figur", "animation_a", "animation_b", "art", "bilder", "mittlerer_abstand_pct"])
        wr.writerows(dubletten)
    print(len(zeilen), "Animationen gemessen,", len(bilder_zeilen), "Bilder,", len(dubletten), "Dubletten-Zeilen")


if __name__ == "__main__":
    main()
