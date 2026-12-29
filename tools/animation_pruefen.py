"""Kopie aus Spiele-Basis werkzeuge/grafik/animation_pruefen.py (Stand 29.12.2026), angepasst für Max:
--figur liest game/grafik/figuren und game/daten/figuren direkt, --blatt/--daten prüfen ein Sheet außerhalb des Spiels
(zum Beispiel aus einem anderen Zweig). Änderungen an der Basis meldet der PR, die Basis selbst bleibt unverändert.

Prüft fertige Pixel-Art-Animationsbilder auf Ruckeln, Flimmern und Pixel-Sauberkeit.

Regeln und Grenzwerte: werkzeuge\\wissen\\pixel-animation-licht.md (nach pixelcore, MIT).

Eingabe: ein Ordner mit PNG-Einzelbildern (alphabetisch sortiert), ein Sprite-Sheet mit --zelle BxH oder
eine Figur des Spiels mit --figur <id> (Sheet und <id>.json über spielpfade.py, aus der Projekt-Wurzel aufrufen).
Mit --figur kommen fps aus "ms", Schleife aus "schleife", die Bildfolge aus "folge" und der Sollweg des Standfußes aus "schritt_px" der Animation, wenn vorhanden.
Die Bilder brauchen einen transparenten Hintergrund.

Beispiele:
  python animation_pruefen.py out\\max\\laufen
  python animation_pruefen.py max_laufen.png --zelle 32x48 --fps 10 --schleife
  python animation_pruefen.py out\\max\\laufen --fps 12 --tempo 40 --schleife --json bericht.json
  python animation_pruefen.py --figur max --animation walk --schleife
  python animation_pruefen.py --figur max --alle      alle Animationen der Figur (Gänge mit Fußprüfung)

Geprüft wird:
  box         Sprung der Körperbox zwischen zwei Bildern: Ausreißer, d. h. mehr als 2,5 x die übliche Änderung
              der Animation und mehr als 4 px, nur bei Schleifen (in Einzelaktionen sind große Posenwechsel
              gewollt). Mit --max-breite/--max-hoehe stattdessen feste Grenzen (pixelcore:
              4/3 px je 60-Hz-Tick für kleine Figuren, sinnvoll bei Animationen mit 1 Tick je Bild)
  naht        dasselbe vom letzten zum ersten Bild (nur mit --schleife)
  fuss        Animation auf der Stelle: Bodenpixel eines Standfußes wandern pro Bild um tempo/fps nach hinten.
              Nur mit --tempo (px/s im Spiel) und --fps (oder --figur mit schritt_px). Richtung egal. Abweichung > --fuss-toleranz px gilt als Rutschen;
              eine Abweichung größer als max(1,5 px, 3/4 Sollweg) gilt als Fußwechsel und wird nicht gezählt.
  einzelpixel deckende Pixel ohne gleichfarbigen Nachbarn (4er-Nachbarschaft), Anteil <= --max-einzel %.
              Nur Hinweis (mit --streng Befund): gerenderte Figuren liegen oft bei 1,4-2 %, pixelcores eigene
              Galerie auch.
  halbtransparent  Pixel mit 0 < Alpha < 255 (Anti-Aliasing oder Neuabtastung), Ziel 0
  farben      Anzahl Farben über alle Bilder (nur Bericht, Grenze mit --max-farben)
  stillstand  längste Folge gleicher Bilder in Sekunden (mit --fps), Idle-Ziel <= 20/60 s

Rückgabewert: 0 kein Befund (Hinweise möglich), 1 mindestens ein Befund, 2 Eingabefehler.
"""

from __future__ import annotations

import argparse
import json
import sys

for _strom in (sys.stdout, sys.stderr):  # Umlaute auch in der Windows-Konsole
    try:
        _strom.reconfigure(encoding="utf-8", errors="replace")
    except (AttributeError, ValueError):
        pass
from pathlib import Path

try:
    from PIL import Image
except ImportError:  # pragma: no cover
    sys.exit("Pillow fehlt: pip install pillow")


def bilder_laden(pfad: Path, zelle: str | None) -> list[Image.Image]:
    if pfad.is_dir():
        dateien = sorted(p for p in pfad.iterdir() if p.suffix.lower() == ".png")
        if not dateien:
            raise ValueError(f"keine PNG-Dateien in {pfad}")
        return [Image.open(p).convert("RGBA") for p in dateien]
    blatt = Image.open(pfad).convert("RGBA")
    if not zelle:
        return [blatt]
    b, h = (int(x) for x in zelle.lower().split("x"))
    if blatt.width % b or blatt.height % h:
        raise ValueError(f"Blatt {blatt.width}x{blatt.height} lässt sich nicht in Zellen {b}x{h} teilen")
    bilder = []
    for y in range(0, blatt.height, h):
        for x in range(0, blatt.width, b):
            z = blatt.crop((x, y, x + b, y + h))
            if z.getbbox():  # leere Zellen am Ende des Blatts auslassen
                bilder.append(z)
    return bilder


WURZEL = Path(__file__).resolve().parent.parent
BLATT: Path | None = None
DATEN: Path | None = None


def figur_laden(fid: str) -> tuple[dict, Image.Image]:
    daten = DATEN or WURZEL / "game" / "daten" / "figuren" / f"{fid}.json"
    blatt = BLATT or WURZEL / "game" / "grafik" / "figuren" / f"{fid}.png"
    d = json.loads(daten.read_text(encoding="utf-8"))
    return d, Image.open(blatt).convert("RGBA")


def figur_bilder(d: dict, blatt: Image.Image, name: str) -> list[Image.Image]:
    """Bilder einer Animation aus dem Sheet (gleiche Logik wie lauf-rig/beine_pruefen.py)."""
    w, h = d["bild"]
    sp = d.get("spalten", 10 ** 9)
    a = d["animationen"][name]
    n = a.get("bilder")
    if n is None:
        vons = sorted(x["von"] for x in d["animationen"].values())
        groesser = [v for v in vons if v > a["von"]]
        gesamt = (blatt.height // h) * min(sp, blatt.width // w)
        n = (groesser[0] if groesser else gesamt) - a["von"]
        if "folge" in a:
            n = min(n, max(a["folge"]) + 1)
    out = []
    for i in range(a["von"], a["von"] + n):
        r, c = divmod(i, sp)
        out.append(blatt.crop((c * w, r * h, (c + 1) * w, (r + 1) * h)))
    if a.get("folge"):  # Abspielreihenfolge, wie das Spiel sie zeigt
        out = [out[k] for k in a["folge"] if k < len(out)]
    return out


def box(bild: Image.Image) -> tuple[int, int, int, int] | None:
    return bild.getchannel("A").point(lambda a: 255 if a > 0 else 0).getbbox()


def bodenpixel(bild: Image.Image) -> list[int]:
    """x-Positionen der deckenden Pixel in der untersten belegten Zeile."""
    bb = box(bild)
    if not bb:
        return []
    y = bb[3] - 1
    px = bild.load()
    return [x for x in range(bild.width) if px[x, y][3] > 0]


def gruppen(xs: list[int]) -> list[tuple[int, int]]:
    """Zusammenhängende Läufe von x-Positionen, z. B. zwei Füße."""
    laeufe: list[tuple[int, int]] = []
    for x in xs:
        if laeufe and x == laeufe[-1][1] + 1:
            laeufe[-1] = (laeufe[-1][0], x)
        else:
            laeufe.append((x, x))
    return laeufe


def einzelpixel(bild: Image.Image) -> tuple[int, int]:
    px = bild.load()
    w, h = bild.size
    deckend = einzeln = 0
    for y in range(h):
        for x in range(w):
            c = px[x, y]
            if c[3] == 0:
                continue
            deckend += 1
            gleich = False
            for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nx, ny = x + dx, y + dy
                if 0 <= nx < w and 0 <= ny < h and px[nx, ny] == c:
                    gleich = True
                    break
            if not gleich:
                einzeln += 1
    return einzeln, deckend


def pruefen(bilder: list[Image.Image], a: argparse.Namespace) -> dict:
    befunde: list[str] = []
    boxen = [box(b) for b in bilder]
    leer = [i for i, bb in enumerate(boxen) if bb is None]
    if leer:
        befunde.append(f"leere Bilder: {', '.join(str(i + 1) for i in leer)} (Figur muss in jedem Bild sichtbar sein)")

    def aenderung(i: int, j: int) -> tuple[int, int] | None:
        bi, bj = boxen[i], boxen[j]
        if not bi or not bj:
            return None
        return (abs((bj[2] - bj[0]) - (bi[2] - bi[0])), abs((bj[3] - bj[1]) - (bi[3] - bi[1])))

    paare_box = [(i, i + 1, "box") for i in range(len(bilder) - 1)]
    if a.schleife and len(bilder) > 2:
        paare_box.append((len(bilder) - 1, 0, "naht"))
    werte = [(i, j, n, aenderung(i, j)) for i, j, n in paare_box]
    werte = [(i, j, n, d) for i, j, n, d in werte if d]
    if a.max_breite is not None or a.max_hoehe is not None:
        # feste Grenzen (pixelcore: 4/3 px je 60-Hz-Tick bei kleinen Figuren)
        gb = a.max_breite if a.max_breite is not None else 10 ** 9
        gh = a.max_hoehe if a.max_hoehe is not None else 10 ** 9
        for i, j, n, (dw, dh) in werte:
            if dw > gb or dh > gh:
                befunde.append(f"{n} Bild {i + 1}->{j + 1}: Box springt um {dw} px Breite / {dh} px Höhe "
                               f"(Grenze {gb}/{gh})")
    elif a.schleife and len(werte) >= 3:
        # Sprung = Ausreißer: deutlich größer als die übliche Änderung dieser Animation
        for k in (0, 1):
            reihe = sorted(d[k] for *_, d in werte)
            median = reihe[len(reihe) // 2]
            grenze = max(4, 2.5 * median)
            for i, j, n, d in werte:
                if d[k] > grenze:
                    befunde.append(f"{n} Bild {i + 1}->{j + 1}: Box springt um {d[k]} px "
                                   f"{'Breite' if k == 0 else 'Höhe'} (üblich {median} px, Grenze {grenze:g})")

    fuss = []
    if a.tempo is not None:
        if not a.fps:
            befunde.append("fuss: --tempo braucht --fps")
        else:
            betrag = abs(a.tempo / a.fps if a.soll_px is None else a.soll_px)
            paare = list(range(len(bilder) - 1)) + ([len(bilder) - 1] if a.schleife else [])
            kandidaten = []  # je Bildwechsel alle Verschiebungen zwischen Bodenkontakten
            for i in paare:
                j = (i + 1) % len(bilder)
                gi, gj = gruppen(bodenpixel(bilder[i])), gruppen(bodenpixel(bilder[j]))
                kandidaten.append((i, j, [(f[0] + f[1]) / 2 - (g[0] + g[1]) / 2 for f in gi for g in gj]))
            # Blickrichtung: die Richtung, in der mehr Bildwechsel einen passenden Fuß haben
            def treffer(soll: float) -> int:
                return sum(any(abs(w - soll) <= a.fuss_toleranz for w in ws) for _, _, ws in kandidaten)
            if a.fuss_toleranz is None:
                a.fuss_toleranz = 0.5 if abs(betrag - round(betrag)) < 0.05 else 1.0
            soll = betrag if treffer(betrag) >= treffer(-betrag) else -betrag
            for i, j, ws in kandidaten:
                if not ws:
                    continue
                weg = min(ws, key=lambda w: abs(w - soll))
                fehler = abs(weg - soll)
                fuss.append(round(weg, 2))
                # sehr großer Fehler = anderer Fuß setzt auf (Fußwechsel), kein Rutschen
                if a.fuss_toleranz < fehler <= max(1.5, 0.75 * betrag):
                    befunde.append(f"fuss Bild {i + 1}->{j + 1}: Standfuß wandert {weg:+.1f} px, "
                                   f"soll {soll:+.1f} px (Rutschen {fehler:.1f} px)")

    ez = ed = 0
    halb = 0
    farben: set[tuple[int, int, int, int]] = set()
    for b in bilder:
        e, d = einzelpixel(b)
        ez += e
        ed += d
        for _, c in b.getcolors(maxcolors=1 << 20) or []:
            if c[3] > 0:
                farben.add(c)
        halb += sum(n for n, c in (b.getcolors(maxcolors=1 << 20) or []) if 0 < c[3] < 255)
    anteil = 100 * ez / ed if ed else 0.0
    hinweise: list[str] = []
    if anteil > a.max_einzel:
        (befunde if a.streng else hinweise).append(f"einzelpixel: {anteil:.2f} % der deckenden Pixel ohne gleichfarbigen Nachbarn "
                       f"(Grenze {a.max_einzel} %)")
    if halb:
        befunde.append(f"halbtransparent: {halb} Pixel mit Teil-Alpha (Kanten geglättet oder neu abgetastet?)")
    if a.max_farben and len(farben) > a.max_farben:
        befunde.append(f"farben: {len(farben)} Farben (Grenze {a.max_farben})")

    laengste = lauf = 1
    for i in range(1, len(bilder)):
        lauf = lauf + 1 if bilder[i].tobytes() == bilder[i - 1].tobytes() else 1
        laengste = max(laengste, lauf)
    still_s = laengste / a.fps if a.fps else None
    if a.idle and still_s is not None and laengste > 1 and still_s > 20 / 60:
        befunde.append(f"stillstand: {laengste} gleiche Bilder hintereinander = {still_s:.2f} s (Idle-Ziel <= 0,33 s)")

    return {
        "bilder": len(bilder),
        "groesse": list(bilder[0].size),
        "boxen": [list(bb) if bb else None for bb in boxen],
        "fussweg_px": fuss,
        "einzelpixel_prozent": round(anteil, 2),
        "halbtransparent": halb,
        "farben": len(farben),
        "laengster_stillstand_bilder": laengste,
        "laengster_stillstand_s": round(still_s, 3) if still_s is not None else None,
        "befunde": befunde,
        "hinweise": hinweise,
    }


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("eingabe", type=Path, nargs="?", help="Ordner mit PNG-Bildern oder ein Sprite-Sheet")
    p.add_argument("--figur", help="Figur des Spiels (Sheet <id>.png und <id>.json über spielpfade.py)")
    p.add_argument("--animation", help="mit --figur: Name der Animation")
    p.add_argument("--alle", action="store_true", help="mit --figur: alle Animationen prüfen")
    p.add_argument("--blatt", type=Path, help="mit --figur: Sheet statt game/grafik/figuren/<id>.png")
    p.add_argument("--daten", type=Path, help="mit --figur: JSON statt game/daten/figuren/<id>.json")
    p.add_argument("--zelle", help="Zellgröße im Sprite-Sheet, z. B. 32x48")
    p.add_argument("--fps", type=float, help="Bilder pro Sekunde der Animation im Spiel")
    p.add_argument("--tempo", type=float, help="Laufgeschwindigkeit im Spiel in px/s (für die Fußprüfung)")
    p.add_argument("--schleife", action="store_true", help="Animation ist eine Schleife (Naht prüfen)")
    p.add_argument("--idle", action="store_true", help="Idle: Stillstand höchstens 20 Ticks")
    p.add_argument("--max-breite", type=int, help="feste Grenze Boxbreite je Bild (sonst Ausreißer-Suche)")
    p.add_argument("--max-hoehe", type=int, help="feste Grenze Boxhöhe je Bild (sonst Ausreißer-Suche)")
    p.add_argument("--max-einzel", type=float, default=1.0, help="Grenze vereinzelte Pixel in %%")
    p.add_argument("--max-farben", type=int, default=0, help="Grenze Farbanzahl (0 = nur Bericht)")
    p.add_argument("--fuss-toleranz", type=float, help="px; Standard 0,5 bei ganzzahligem Sollweg, sonst 1 (Rundung)")
    p.add_argument("--streng", action="store_true", help="Hinweise (Einzelpixel) zählen als Befund")
    p.add_argument("--json", type=Path, help="Bericht zusätzlich als JSON schreiben")
    a = p.parse_args(argv)
    global BLATT, DATEN
    BLATT, DATEN = a.blatt, a.daten
    a.soll_px = None

    if a.figur:
        try:
            d, blatt = figur_laden(a.figur)
        except (OSError, ValueError) as fehler:
            print(f"Fehler: {fehler}", file=sys.stderr)
            return 2
        namen = list(d["animationen"]) if a.alle else [a.animation]
        if not namen or namen == [None]:
            print("Fehler: --figur braucht --animation oder --alle", file=sys.stderr)
            return 2
        ergebnis = 0
        berichte = {}
        for name in namen:
            if name not in d["animationen"]:
                print(f"Fehler: Animation {name} fehlt in {a.figur}.json", file=sys.stderr)
                return 2
            an = d["animationen"][name]
            einzeln = argparse.Namespace(**vars(a))
            einzeln.schleife = a.schleife or bool(an.get("schleife"))
            if an.get("ms") and not a.fps:
                einzeln.fps = 1000 / an["ms"]
            bilder = figur_bilder(d, blatt, name)
            if an.get("schritt_px") and a.tempo is None and len(bilder) > 1:
                einzeln.tempo = 0.0  # Fußprüfung an, Sollweg kommt aus schritt_px
                einzeln.soll_px = an["schritt_px"] / len(bilder)
                if not einzeln.fps:
                    einzeln.fps = 1.0
            if len(bilder) < 2:
                continue
            r = pruefen(bilder, einzeln)
            berichte[name] = r
            ergebnis = max(ergebnis, _ausgeben(f"{a.figur}/{name}", r))
        if a.json:
            a.json.write_text(json.dumps(berichte, ensure_ascii=False, indent=2), encoding="utf-8")
        return ergebnis

    if not a.eingabe:
        p.error("Eingabe oder --figur angeben")
    try:
        bilder = bilder_laden(a.eingabe, a.zelle)
    except (OSError, ValueError) as fehler:
        print(f"Fehler: {fehler}", file=sys.stderr)
        return 2
    groessen = {b.size for b in bilder}
    if len(groessen) > 1:
        print(f"Fehler: Bilder haben verschiedene Größen {sorted(groessen)}", file=sys.stderr)
        return 2

    r = pruefen(bilder, a)
    if a.json:
        a.json.write_text(json.dumps(r, ensure_ascii=False, indent=2), encoding="utf-8")
    return _ausgeben(str(a.eingabe), r)


def _ausgeben(titel: str, r: dict) -> int:
    print(f"{titel}: {r['bilder']} Bilder {r['groesse'][0]}x{r['groesse'][1]}, {r['farben']} Farben, "
          f"Einzelpixel {r['einzelpixel_prozent']} %")
    if r["fussweg_px"]:
        print(f"  Fußweg pro Bild: {r['fussweg_px']}")
    for b in r["befunde"]:
        print(f"  BEFUND {b}")
    for h in r["hinweise"]:
        print(f"  HINWEIS {h}")
    if not r["befunde"]:
        print("  OK")
    return 1 if r["befunde"] else 0

if __name__ == "__main__":
    sys.exit(main())
