#!/usr/bin/env python3
"""an-a: Ambiente-Streifen (game/grafik/ambiente/*.png): Bestand, Messung, Kontaktbögen.

Aufruf:
  python3 an-a_ambiente.py            Bestand + Messung -> belege/an-a/ambiente.csv
  python3 an-a_ambiente.py boegen     zusätzlich Kontaktbögen -> belege/an-a/boegen/ambiente_NN.png
  python3 an-a_ambiente.py gif STREIFEN BILDER FPS ZIEL.gif    ein Streifen als GIF in Spieltempo

Woher die Bildzahl kommt: (1) Effekt-Einträge `art: bild` in game/daten/raeume/*.json
(bilder, fps, ablauf, pause, wenn, spricht), (2) Aufrufe im Code (`AMBIENTE + "x.png", N`),
(3) sonst geschätzt aus dem Streifen (leere Spalten zwischen den Bildern), als "geschätzt" markiert.

Gemessen je Streifen: leere Bilder, gleiche Nachbarbilder (Stillstand), mittlerer und größter
Schritt (mittlere Farbabweichung je Pixel der gemeinsamen Fläche, 0..255), Ruck (größter/mittlerer
Schritt), Schleifennaht (letztes->erstes Bild gegen den mittleren Schritt), Schwankung der
Deckfläche und Sprung der mittleren Helligkeit.
"""
import csv
import importlib.util
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageStat

_spec = importlib.util.spec_from_file_location("ana", Path(__file__).with_name("an-a_gemeinsam.py"))
ana = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ana)

W = ana.W
ORDNER = W / "game/grafik/ambiente"
ZIEL = ana.ZIEL
ALPHA = 24


def eintraege():
    """Effekt-Einträge aus den Raumdaten: stem -> Liste (abschnitt, raum, dict)."""
    aus = {}

    def lauf(o, abschnitt, raum):
        if isinstance(o, dict):
            if o.get("art") == "bild" and "bild" in o:
                stem = Path(o["bild"]).stem
                aus.setdefault(stem, []).append((abschnitt, raum, o))
            for k, v in o.items():
                lauf(v, abschnitt, raum)
        elif isinstance(o, list):
            for v in o:
                lauf(v, abschnitt, raum)

    for f in sorted((W / "game/daten/raeume").glob("*.json")):
        d = json.loads(f.read_text())
        raeume = d.get("raeume", d)
        if isinstance(raeume, dict):
            for raum, inhalt in raeume.items():
                lauf(inhalt, f.stem, raum)
        else:
            lauf(d, f.stem, "?")
    return aus


def code_stellen():
    """Aufrufe im Code: stem -> Liste (datei:zeile, bilder oder None, fps oder None)."""
    aus = {}
    dateien = list((W / "game/skripte").rglob("*.gd")) + list((W / "game/game").rglob("*.gd"))
    for f in dateien:
        for nr, zeile in enumerate(f.read_text(errors="ignore").splitlines(), 1):
            for m in re.finditer(r'([a-z0-9_]+)\.png"', zeile):
                stem = m.group(1)
                if not (ORDNER / (stem + ".png")).exists():
                    continue
                if "ambiente" not in zeile and "AMBIENTE" not in zeile:
                    continue
                rest = zeile[m.end():]
                zahl = re.match(r"\s*,\s*(\d+)", rest)
                fps = re.match(r"\s*,\s*\d+\s*,\s*(?:[A-Za-z_.0-9]*\([^()]*(?:\([^()]*\)[^()]*)*\)[^,]*|[^,(]+)\s*,\s*([\d.]+)", rest)
                aus.setdefault(stem, []).append(
                    (f"{f.relative_to(W / 'game')}:{nr}", int(zahl.group(1)) if zahl else None,
                     float(fps.group(1)) if fps else None))
    # Konstanten (KAPSEL_BILD, TRAUM_BILD) und ihre Verwendung
    return aus


# Von Hand aus dem Code nachgetragen (Konstante oder Aufruf, den das Muster nicht trifft):
# stem -> (bilder, fps, ablauf, Fundstelle)
NACHGETRAGEN = {
    "effekt_bohnenranke": (10, 6.0, "einmalig", "game/rooms/dorfplatz/hotspots/erdfleck/hotspot_erdfleck.gd:67"),
    "effekt_pilz": (6, 8.0, "einmalig", "game/rooms/klassenzimmer/hotspots/kessel/hotspot_kessel.gd:81"),
    "effekt_fluch_kaese": (5, 8.0, "einmalig", "game/rooms/thronsaal/room_thronsaal.gd:80"),
    "effekt_niesrosen": (6, 4.0, "einmalig", "game/rooms/zauberwald/room_zauberwald.gd:70"),
    "effekt_staubwolke": (5, 6.0, "einmalig", "game/rooms/dachboden/room_dachboden.gd:605"),
    "effekt_verwandlung": (3, 5.0, "einmalig", "game/rooms/dachboden/room_dachboden.gd:601"),
    "funken": (4, 12.0, "einmalig", "game/rooms/schmiede/room_schmiede.gd:75"),
    "w3_faecher_oeffnen_v02": (6, 8.0, "einmalig, hält", "skripte/welt_3.gd:2082"),
    "w3_kopieren_v02": (8, 9.0, "einmalig, hält", "skripte/welt_3.gd:2122"),
    "w3_hausmeister_rollen": (6, 9.0, "schleife", "skripte/welt_3.gd:2223"),
    "w3_hologramm": (6, 9.0, "schleife", "skripte/welt_3.gd:2251"),
    "w3_portal": (8, 9.0, "einmalig 0-3, dann Schleife", "skripte/welt_3.gd:2295"),
    "w3_verwandlung": (6, 14.3, "einmalig (Tween 0,42 s)", "skripte/welt_3.gd:2433"),
    "w3_verwandlung_figur": (6, 14.3, "einmalig (Tween 0,42 s)", "skripte/welt_3.gd:2433"),
    "w3_kapsel_max_v02": (4, "", "Einzelbilder vom Code gesetzt", "skripte/welt_3.gd:2478"),
    "w3_sofa_traum": (1, "", "Standbild", "skripte/welt_3.gd:2012"),
}


def schaetze_bilder(bild):
    """Bildzahl aus leeren Spalten schätzen (nur als Notbehelf)."""
    a = bild.getchannel("A").point(lambda v: 255 if v > ALPHA else 0)
    w, h = bild.size
    spalten = [a.crop((x, 0, x + 1, h)).getbbox() is not None for x in range(w)]
    for n in range(16, 1, -1):
        if w % n:
            continue
        b = w // n
        if all(not spalten[i * b] or not spalten[i * b - 1] for i in range(1, n)):
            return n
    return 1


def diff(a, b):
    """Mittlere Abweichung je Pixel der gemeinsamen Deckfläche (0..255) und Flächen."""
    ma = a.getchannel("A").point(lambda v: 255 if v > ALPHA else 0)
    mb = b.getchannel("A").point(lambda v: 255 if v > ALPHA else 0)
    vereinigt = ImageChops.lighter(ma, mb)
    flaeche = ImageStat.Stat(vereinigt).sum[0] / 255.0
    if flaeche == 0:
        return 0.0
    grund = Image.new("RGB", a.size, (0, 0, 0))
    ra = Image.composite(a.convert("RGB"), grund, ma)
    rb = Image.composite(b.convert("RGB"), grund, mb)
    d = ImageChops.difference(ra, rb).convert("L")
    # Pixel, die nur in einem Bild decken, zählen voll
    nur = ImageChops.difference(ma, mb)
    d = ImageChops.lighter(d, nur)
    return ImageStat.Stat(d, vereinigt).mean[0]


def messen(pfad, n):
    bild = Image.open(pfad).convert("RGBA")
    w, h = bild.size
    b = w // n
    teile = [bild.crop((i * b, 0, (i + 1) * b, h)) for i in range(n)]
    flaechen, hell = [], []
    for t in teile:
        m = t.getchannel("A").point(lambda v: 255 if v > ALPHA else 0)
        f = ImageStat.Stat(m).sum[0] / 255.0
        flaechen.append(f)
        hell.append(ImageStat.Stat(t.convert("L"), m).mean[0] if f else 0.0)
    leer = sum(1 for f in flaechen if f == 0)
    schritte = [diff(teile[i], teile[i + 1]) for i in range(n - 1)]
    naht = diff(teile[-1], teile[0]) if n > 1 else 0.0
    mittel = sum(schritte) / len(schritte) if schritte else 0.0
    gleich = sum(1 for s in schritte if s < 0.05)
    voll = [f for f in flaechen if f]
    return {
        "breite": b, "hoehe": h, "rest_px": w - b * n, "leer": leer,
        "gleiche_nachbarn": gleich,
        "schritt_mittel": round(mittel, 1), "schritt_max": round(max(schritte), 1) if schritte else 0,
        "ruck": round(max(schritte) / mittel, 2) if mittel else 0,
        "ruck_bild": schritte.index(max(schritte)) + 1 if schritte else "",
        "naht": round(naht, 1), "naht_faktor": round(naht / mittel, 2) if mittel else 0,
        "flaeche_schwank_pct": round(100 * (max(voll) - min(voll)) / max(voll), 1) if voll else 0,
        "hell_spanne": round(max(hell) - min(hell), 1) if hell else 0,
    }, teile


RAUM_WELT = {"dorfplatz": "welt-1", "klassenzimmer": "welt-1", "schmiede": "welt-1", "zauberwald": "welt-1",
             "thronsaal": "welt-2", "dachboden": "prolog/zwischenspiele"}


def welt(stem, stellen, code=()):
    if stellen:
        return stellen[0][0]
    if stem.startswith("w3_"):
        return "welt-3"
    for stelle in code:
        for raum, w in RAUM_WELT.items():
            if f"/{raum}/" in stelle[0]:
                return w
    m = re.search(rf"ziel:\s*{re.escape(stem)}\s*\n\s*raum:\s*(w\d)_", (W / "tools/ambiente.yaml").read_text())
    if m:
        return "welt-" + m.group(1)[1]
    return "?"


def main():
    mit_boegen = len(sys.argv) > 1 and sys.argv[1] == "boegen"
    eff = eintraege()
    code = code_stellen()
    yaml_text = (W / "tools/ambiente.yaml").read_text()
    layout_text = "".join(p.read_text() for p in (W / "tools/layout").glob("*.yaml"))
    zeilen, bogen_daten = [], []
    for pfad in sorted(ORDNER.glob("*.png")):
        stem = pfad.stem
        e, c = eff.get(stem, []), code.get(stem, [])
        n, quelle = None, ""
        if e:
            n, quelle = int(e[0][2].get("bilder", 1)), "Raumdaten"
        elif any(x[1] for x in c):
            n, quelle = next(x[1] for x in c if x[1]), "Code"
        if stem in NACHGETRAGEN:
            n, quelle = NACHGETRAGEN[stem][0], "Code (nachgetragen)"
        if n is None:
            n, quelle = schaetze_bilder(Image.open(pfad).convert("RGBA")), "geschätzt"
        fps = e[0][2].get("fps", 8) if e else ""
        ablauf = e[0][2].get("ablauf", "schleife") if e else ""
        if stem in NACHGETRAGEN:
            fps, ablauf = NACHGETRAGEN[stem][1], NACHGETRAGEN[stem][2]
        pause = e[0][2].get("pause", "") if e else ""
        if e or c:
            status = "genutzt"
        elif (ORDNER / (stem + "_v02.png")).exists() or re.search(r"_v02$", stem) is None and any(
                p.stem.startswith(stem + "_") and p.stem.endswith("_v02") for p in ORDNER.glob("*.png")):
            status = "abgelöst (v02 vorhanden)"
        elif stem in layout_text:
            status = "nur im Layout"
        else:
            status = "ungenutzt"
        m, teile = messen(pfad, max(1, n))
        dauer = round(n / float(fps), 2) if fps else ""
        zeilen.append({
            "abschnitt": welt(stem, e, c), "streifen": stem, "bilder": n, "bildzahl_aus": quelle,
            "fps": fps, "dauer_s": dauer, "ablauf": ablauf, "pause": pause, "status": status,
            "raeume": "; ".join(sorted({f"{a}/{r}" for a, r, _ in e})),
            "code": "; ".join(x[0] for x in c[:3]),
            "in_ambiente_yaml": "ja" if re.search(rf"ziel:\s*{re.escape(stem)}\b", yaml_text) else "nein",
            **m,
        })
        bogen_daten.append((stem, n, fps, ablauf, status, teile))
    felder = list(zeilen[0].keys())
    with open(ZIEL / "ambiente.csv", "w", newline="") as f:
        s = csv.DictWriter(f, fieldnames=felder)
        s.writeheader()
        s.writerows(zeilen)
    zahl = {}
    for z in zeilen:
        zahl[z["status"]] = zahl.get(z["status"], 0) + 1
    print(len(zeilen), "Streifen:", zahl)
    if mit_boegen:
        boegen(bogen_daten)


def boegen(daten, je_bogen=14, zielhoehe=72, breite_max=1500):
    ziel = ZIEL / "boegen"
    ziel.mkdir(exist_ok=True)
    for alt in ziel.glob("ambiente_*.png"):
        alt.unlink()
    seite, nr = [], 1
    for d in daten:
        seite.append(d)
        if len(seite) == je_bogen:
            _bogen(seite, ziel / f"ambiente_{nr:02d}.png", zielhoehe, breite_max)
            seite, nr = [], nr + 1
    if seite:
        _bogen(seite, ziel / f"ambiente_{nr:02d}.png", zielhoehe, breite_max)


def _bogen(seite, pfad, zielhoehe, breite_max):
    rand, text_b = 4, 190
    reihen = []
    for stem, n, fps, ablauf, status, teile in seite:
        b, h = teile[0].size
        f = min(zielhoehe / h, (breite_max - text_b) / (n * (b + 2)))
        f = min(f, 3.0)
        if f >= 1:
            f = max(1, int(f))
        nb, nh = max(1, round(b * f)), max(1, round(h * f))
        reihen.append((stem, n, fps, ablauf, status, [t.resize((nb, nh), Image.NEAREST) for t in teile], nb, nh, f))
    breite = max(text_b + r[1] * (r[6] + 2) for r in reihen) + rand
    hoehe = sum(max(r[7], 34) + rand for r in reihen) + rand
    bild = Image.new("RGB", (breite, hoehe), (36, 39, 48))
    z = ImageDraw.Draw(bild)
    y = rand
    for stem, n, fps, ablauf, status, teile, nb, nh, f in reihen:
        z.text((4, y), stem[:30], fill=(255, 230, 120))
        z.text((4, y + 11), f"{n} B, {fps} fps, {ablauf or '-'}", fill=(220, 220, 220))
        z.text((4, y + 22), f"{status}, x{f:.2g}", fill=(170, 170, 170))
        x = text_b
        for t in teile:
            grund = Image.new("RGB", t.size, (120, 126, 138))
            grund.paste(t, (0, 0), t)
            bild.paste(grund, (x, y))
            x += nb + 2
        y += max(nh, 34) + rand
    bild.quantize(128).save(pfad, optimize=True)


def gif(stem, n, fps, ziel, skala=3):
    """Ein Streifen als GIF in Spieltempo (Schleife)."""
    bild = Image.open(ORDNER / (stem + ".png")).convert("RGBA")
    b = bild.width // n
    bilder = []
    for i in range(n):
        t = bild.crop((i * b, 0, (i + 1) * b, bild.height))
        g = Image.new("RGB", t.size, (120, 126, 138))
        g.paste(t, (0, 0), t)
        bilder.append(g.resize((g.width * skala, g.height * skala), Image.NEAREST))
    bilder[0].save(ziel, save_all=True, append_images=bilder[1:], duration=round(1000 / fps), loop=0, optimize=True)
    print(ziel, Path(ziel).stat().st_size // 1024, "KB")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "gif":
        # an-a_ambiente.py gif STREIFEN BILDER FPS ZIEL.gif
        gif(sys.argv[2], int(sys.argv[3]), float(sys.argv[4]), sys.argv[5])
    else:
        main()
