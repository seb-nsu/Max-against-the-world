"""Finale-Gesten aus den Posenbögen PF-P01 bis PF-P11 und den Figurenbildern PF-F11 bis PF-F13 (eine Pose je Bild).

Ablauf wie in Welt 4 (tools/grafik_w4/gesten_w4.py):
1. Jeder Bogen wird mit tools/grafik_w4/bew_w4.py --probe auf das Spiel-Sprite umgerechnet (Streifen R plus Posen).
2. Danach werden Schuhfarben unten im Bild nachgezogen (figur.py macht weiße Turnschuhe zu Haut und braune Schuhe
   lila; Opas Pantoffeln und Max' Turnschuhe kommen braun heraus): nur in den untersten Zeilen jeder Pose.
3. gesten_w4.py baut nach tools/grafik_finale/gesten_folgen.txt die Gesten in die Spielblätter.
Zeldinas Gesten liegen auf ihrem Finale-Blatt zeldina_finale (Stand aus PF-F14, figuren_stand.py; Gang aus dem
Lauf-Rig), nicht auf dem Welt-1-Blatt mit dem Umzugskarton.

Aufruf: python3 tools/grafik_finale/gesten_finale.py <ordner mit den PF-Bögen> [arbeitsordner] [quelle …]
"""
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
B = ["--dick", "0", "--linien", "0.4", "--saett", "1.3", "--probe"]
MAX = ["--haar", "181425:733e39:0.3", "--farbtausch", "5a6988:3a4466,3a4466:262b44"]   # Hoodie eine Stufe dunkler, wie im Stand
MAX_HELL = ["--haar", "181425:733e39:0.3", "--farbtausch", "5a6988:3a4466"]   # Jeans bleiben blau

# figur, quelle, bogen, posen, weitere Optionen (ein absoluter Bogenpfad gilt statt des Ordners)
NA = "/mnt/project-files/prio1/quellen_031220/nacharbeit/"
# Grafik-Reste 5.12. (Thread „Offene Grafik und Animationen“); Bögen auch auf E: unter generiert/gemini/finale/grafik-reste
GR = "/mnt/project-files/grafik-reste-0512/quellen/"
GOLD = ["--zusatzfarben", "fee761,feae34,f77622", "--farben", "26"]
BOEGEN = [
    ("oma", "p01", "PF-P01_oma", 4, []),
    ("oma", "p02", "PF-P02_oma2", 3, []),
    ("oma", "f13", "PF-F13_oma_gabel", 1, []),
    ("mutter", "p03", "PF-P03_mutter", 4, []),
    ("opa", "p04", "PF-P04_opa_finale", 4, ["--ref-pose", "1"]),
    ("opa", "p05", "PF-P05_opa_finale2", 4, []),
    ("opa", "f12", "PF-F12_opa_zuendkapsel", 1, []),
    ("zeldina_finale", "p06", "PF-P06_zeldina_finale", 4, []),
    ("max", "p08", "PF-P08_max_finale", 2, MAX),
    ("max", "f11", "PF-F11_max_goldene_fernbedienung", 1, MAX),
    ("max", "p10", "PF-P10_max_gezogen", 2, MAX_HELL + ["--ref-pose", "1"]),
    ("pixel", "p09", "PF-P09_pixel_finale_v2", 1, ["--bodenreste"]),   # nur Pose 1; die liegende ist fürs Abspann-Foto
    ("pixel", "p11", "PF-P11_pixel_gezogen", 2, ["--ref-pose", "1"]),
    ("pixel", "f15", "PF-F15_pixel_schrank", 1, ["--hoehe", "50"]),   # liegt auf dem Schrank; kein Stand im Bild, Höhe fest
    ("mutter", "b05", "PF-B05_mutter_liste", 4, []),
    ("zeldina_finale", "b06", "PF-B06_zeldina_zauberstab", 3, ["--zusatzfarben", "fee761,feae34,f77622", "--zusatz-min", "0"]),   # Funken gelb
    # Nacharbeit Welt 1 und 2 (4. Dezember, Bögen aus der PC-Liste AP-08 bis AP-13)
    ("pixel", "w1p01", NA + "W1-P01_pixel_niest_204041", 3, []),
    ("zeldina", "w1p02", NA + "W1-P02_zeldina_thronsaal", 2, []),
    ("max", "w2p62", NA + "W2-P62_max_kaugummi", 3, MAX_HELL + ["--bodenreste"]),
    # Landung: Pixel sitzt auf Max' Kopf (Pixels Grautöne dazu); Höhe aus dem Maßstab von W2-P62 (Stand 700 → 185)
    ("max", "w2p64", NA + "W2-P64_max_landung_v2", 2, MAX_HELL + ["--hoehe", "182", "--ref-pose", "2", "--bodenreste", "--haar", "181425:733e39:0.5",
                                                              "--zusatzfarben", "f4f4f8,c0cbdc,8b9bb4", "--farben", "28"]),
    # Nil-Ankunft (Codex-Tiefenreview 05.12.): Max schüttelt im Sitzen den Sneaker aus, Pixel bleibt auf dem Kopf; wie W2-P64
    ("max", "w2p65", NA + "W2-P65_max_sneaker", 3, MAX_HELL + ["--hoehe", "185", "--ref-pose", "2", "--bodenreste", "--haar", "181425:733e39:0.5",
                                                           "--haar", "262b44:733e39:0.4",   # Haar landet hier im Hoodie-Schatten
                                                           "--zusatzfarben", "f4f4f8,c0cbdc,8b9bb4", "--farben", "28"]),
    # Welt 3, Ankunft: Max sitzt nass in der Pfütze, Pixel auf dem Kopf, dann springt Pixel ab (W3-F21, F21b,
    # beide Konzeptblätter nebeneinander); kein Stand im Bild, Höhe so, dass der Kopf so groß ist wie im Stand; Kater wie Pixel getönt
    ("max", "w3f21", NA + "W3-F21_max_pfuetze_bogen", 2, MAX_HELL + ["--hoehe", "145", "--ref-pose", "1", "--bodenreste",
                                                                "--haar", "181425:733e39:0.5", "--zusatzfarben",
                                                                "f4f4f8,c0cbdc,8b9bb4,8fb4d8,5b6ee1", "--farben", "30"]),
    # Zwischenspiel 3: Pixel schläft auf dem gestreiften Handtuch aus Welt 3 (W3-N-05); kein Stand im Bild, Höhe fest
    # Zwischenspiele (PF-F08 bis F10): Max landet mit dem Mitbringsel im Arm (Ei, Kornsack, Energiezelle)
    ("max", "f08", GR + "PF-F08-10_max_mitbringsel", 3, MAX_HELL + GOLD),
    ("pixel", "w3n05", NA + "W3-N05_pixel_handtuch", 1, ["--hoehe", "44", "--zusatzfarben", "2ce8f5,1ba8b8,f4f4f8",
                                                         "--farben", "24"]),
]

# Schuhe: figur → (Zeilen von unten, {Farbe im Bogen: Farbe im Stand})
SCHUHE = {
    "oma": (14, {"532d4f": "603c32", "2e0522": "3a201c"}),
    "mutter": (14, {"f2c7ac": "ececf0", "e8b796": "c1c1c4", "c28569": "b2b2be"}),
    "opa": (12, {"733e39": "a22633"}),
    "max": (12, {"733e39": "e43b44"}),
}


def hex_rgb(h):
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def schuhe_nachziehen(stamm, figur):
    if figur not in SCHUHE:
        return
    zeilen, tausch = SCHUHE[figur]
    m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
    w = m["bild"][0]
    a = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA")).copy()
    for i, key in enumerate(m["folge"]):
        if key == "R":
            continue
        teil = a[:, i * w:(i + 1) * w]
        ys = np.nonzero(teil[..., 3].any(1))[0]
        unten = teil[max(0, ys.max() + 1 - zeilen):ys.max() + 1]
        for von, nach in tausch.items():
            treffer = (unten[..., :3] == hex_rgb(von)).all(-1) & (unten[..., 3] > 0)
            unten[treffer, :3] = hex_rgb(nach)
    Image.fromarray(a).save(str(stamm) + ".png")


# Pixels Fell ist auf den Finale-Bögen fast weiß; bew_w4 hält große weiße Flächen für Karo-Reste und schneidet sie
# heraus. Vorher auf das Hellgrau des Spiel-Sprites (c0cbdc) tönen.
WEISS_TOENEN = {"p09", "p11", "f15", "w3n05", "w3f21"}
# PF-F15: die gemalte Schrankkante (Zeilen 492 bis 502) neben Pfote und Schwanz weg; unter dem Bauch bleibt sie Kontur
SCHRANKKANTE = (492, 503)


def weiss_toenen(pfad, ziel, rechts_weg=None, kante=None, breit=False):
    a = np.asarray(Image.open(pfad).convert("RGB")).astype(float)
    if kante:
        y0, y1 = kante
        mag = (a[..., 0] > 200) & (a[..., 1] < 80) & (a[..., 2] > 200)
        frei = mag[y1] & mag[y0 - 4]   # weder Figur darunter noch darüber
        a[y0:y1, frei] = (255, 0, 255)
    if rechts_weg:   # zweite Figur weg (sie ragt in den Rahmen der ersten und zerschneidet sie)
        a[:, rechts_weg:] = (255, 0, 255)
    if kante or breit:   # liegende Figur breiter als das halbe Blatt: figur.blatt_lesen hielte ihre Zeilen für Bodenlinien
        rand = np.full((a.shape[0], a.shape[1] // 2 + 200, 3), (255, 0, 255), float)
        a = np.concatenate([rand, a, rand], 1)
    hell = a.min(-1)
    weiss = (hell > 185) & (a.max(-1) - hell < 30)
    a[weiss] = a[weiss] * (np.array([192, 203, 220]) / 235.0)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(ziel)
    return ziel


# W2-P62: Gemini malt die Jeans so dunkel wie den Hoodie, die Umrechnung legt beide auf die Hoodie-Farben. Unter dem
# Saum (ab 60 % der Höhe) auf die Jeansfarben des Stands zurück; die Kaugummiblase (Rot in der oberen Hälfte) rosa.
def jeans_und_blase(stamm):
    m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
    w = m["bild"][0]
    a = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA")).copy()
    for i, key in enumerate(m["folge"]):
        if key == "R":
            continue
        t = a[:, i * w:(i + 1) * w]
        ys = np.nonzero(t[..., 3].any(1))[0]
        y0, y1 = ys.min(), ys.max()
        beine = t[int(y0 + 0.6 * (y1 - y0)):y1 - 9]
        for von, nach in (("3a4466", "124e89"), ("262b44", "3a4466")):
            treffer = (beine[..., :3] == hex_rgb(von)).all(-1) & (beine[..., 3] > 0)
            beine[treffer, :3] = hex_rgb(nach)
        oben = t[:int(y0 + 0.5 * (y1 - y0))]
        treffer = (oben[..., :3] == hex_rgb("e43b44")).all(-1) & (oben[..., 3] > 0)
        oben[treffer, :3] = hex_rgb("ee7fb4")
    Image.fromarray(a).save(str(stamm) + ".png")


# W1-P02: Pose 1 zeigt den Stab schon in der Luft über der Hand. Im Spiel fliegt er als eigenes Bild
# (props/w1_zauberstab.png, aus genau diesem Teil geschnitten) und landet dort; im Posenbild bleibt nur die Figur.
def nur_groesster_teil(stamm, pose):
    from scipy import ndimage
    m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
    w = m["bild"][0]
    a = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA")).copy()
    i = m["folge"].index(str(pose))
    t = a[:, i * w:(i + 1) * w]
    lab, n = ndimage.label(t[..., 3] > 0, np.ones((3, 3)))
    if n > 1:
        groesse = ndimage.sum(t[..., 3] > 0, lab, range(1, n + 1))
        t[(lab > 0) & (lab != np.argmax(groesse) + 1)] = 0
    Image.fromarray(a).save(str(stamm) + ".png")


# PF-F08: Rot der Turnschuhe landet in der Umrechnung auch im Halsschatten; oben (Kopf und Hals) auf den Hautschatten.
def hals_ohne_rot(stamm):
    m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
    w = m["bild"][0]
    a = np.asarray(Image.open(str(stamm) + ".png").convert("RGBA")).copy()
    for i, key in enumerate(m["folge"]):
        if key == "R":
            continue
        t = a[:, i * w:(i + 1) * w]
        ys = np.nonzero(t[..., 3].any(1))[0]
        oben = t[:int(ys.min() + 0.45 * (ys.max() - ys.min()))]
        for von in ("e43b44", "a22633"):
            treffer = (oben[..., :3] == hex_rgb(von)).all(-1) & (oben[..., 3] > 0)
            oben[treffer, :3] = hex_rgb("c28569")
    Image.fromarray(a).save(str(stamm) + ".png")


# PF-B06: das Riegelblech an der Wand (Pose 1 und 3) gehört nicht zur Figur; im Spiel sitzt der Riegel an der Luke.
OHNE = {"b06": [(452, 228, 480, 315), (1290, 225, 1352, 300)]}


def main():
    quelle = Path(sys.argv[1])
    arbeit = Path(sys.argv[2] if len(sys.argv) > 2 else "/tmp/claude-0/fin_posen")
    env = dict(os.environ, W4_ARBEIT=str(arbeit), GESTEN_SPEZ=str(Path(__file__).with_name("gesten_folgen.txt")))
    nur = set(sys.argv[3:])   # optional: nur diese Quellen (etwa f15)
    for figur, q, bogen, n, extra in BOEGEN:
        if nur and q not in nur:
            continue
        folge = ",".join(["R"] + [str(i) for i in range(1, n + 1)])
        bogen_pfad = quelle / f"{bogen}.png"
        if q in WEISS_TOENEN:
            arbeit.mkdir(parents=True, exist_ok=True)
            bogen_pfad = weiss_toenen(bogen_pfad, arbeit / f"{bogen}_getoent.png", 600 if q == "p09" else None,
                                     SCHRANKKANTE if q == "f15" else None, q == "w3n05")
        if q in OHNE:   # gemalte Gegenstände neben der Figur vorher auf Magenta
            arbeit.mkdir(parents=True, exist_ok=True)
            a = np.asarray(Image.open(bogen_pfad).convert("RGB")).copy()
            for x0, y0, x1, y1 in OHNE[q]:
                a[y0:y1, x0:x1] = (255, 0, 255)
            bogen_pfad = arbeit / f"{q}_ohne.png"
            Image.fromarray(a).save(bogen_pfad)
        r = subprocess.run([sys.executable, str(WURZEL / "tools/grafik_w4/bew_w4.py"), figur, q,
                            str(bogen_pfad), "--posen", str(n), "--folge", folge] + B + extra,
                           env=env, capture_output=True, text=True)
        print(figur, q, (r.stdout.strip().splitlines() or [r.stderr[-300:]])[-1])
        schuhe_nachziehen(arbeit / figur / "bewegungen" / f"{figur}_{q}", figur)
        if q == "w1p02":
            nur_groesster_teil(arbeit / figur / "bewegungen" / f"{figur}_{q}", 1)
        if q == "b06":   # Rest vom Riegelblech neben der Hand
            nur_groesster_teil(arbeit / figur / "bewegungen" / f"{figur}_{q}", 3)
        if q == "f08":
            hals_ohne_rot(arbeit / figur / "bewegungen" / f"{figur}_{q}")
        if q == "w2p62":
            jeans_und_blase(arbeit / figur / "bewegungen" / f"{figur}_{q}")
    figuren = sorted({f for f, q, *_ in BOEGEN if q in nur}) if nur else []
    r = subprocess.run([sys.executable, str(WURZEL / "tools/grafik_w4/gesten_w4.py"), str(arbeit)] + figuren,
                       env=env, capture_output=True, text=True)
    print(r.stdout[-3000:], r.stderr[-2000:])


if __name__ == "__main__":
    main()
