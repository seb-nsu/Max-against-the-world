"""Abspann-Fotos (FI_ABSP_NAR_0100 bis 0150) aus Hintergründen, Spielblättern und den Abspann-Requisiten (PF-G15).

Wie in docs/grafik/02-prolog-und-finale.md, Abschnitt Abspann-Fotos: kein neues Gruppenbild, sondern zusammengesetzt,
damit jede Figur aussieht wie im Spiel. Jedes Foto ist ein Sofortbild (heller Rand, unten breiter, dort die
Unterschrift in Pixelify Sans) auf dunklem Grund, 640×360. Foto 4 gibt es zweimal (Goblin-Weg A und B), Weg B
mit Modell 08/15 oder, ohne ihn, mit Pixel.

Requisiten: aus PF-G15 freigestellt, verkleinert und auf wenige Farben gebracht (Badewanne, zwei Teller Kuchen,
drei Schilder; das Maßband halten Zeldina und Oma schon in ihren Posen). Pixel liegend: Pose 2 aus PF-P09 über tools/grafik_w4/bew_w4.py.

Aufruf: python3 tools/grafik_finale/abspann_fotos.py [quellordner] [arbeitsordner]
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

WURZEL = Path(__file__).resolve().parents[2]
SPIEL = WURZEL / "game"
ZIEL = SPIEL / "grafik/einblendungen"
HG = SPIEL / "grafik/hintergruende"
SCHRIFT = SPIEL / "schriften/pixelify-sans.ttf"
DUNKEL = (24, 20, 37)
RAND = (240, 234, 220)

# Requisiten im Bogen PF-G15 (Pixel im Original): Kasten, Zielbreite, Drehung in Grad
REQUISITEN = {
    "wanne": ((40, 281, 418, 486), 150, 0),
    "teller": ((466, 317, 704, 459), 58, 0),
    "schilder": ((736, 251, 1005, 473), 74, 0),
}
# Opas Blumenkasten mit Niesrosen (PF-G16, Codex-Tiefenreview 05.12.): zu und aufgeblüht, gleich große Kästen
BLUMENKASTEN = {
    "kasten_zu": ((264, 40, 1224, 1370), 30, 0),
    "kasten_auf": ((1587, 40, 2547, 1370), 30, 0),
}


def requisit(quelle, name, farben=14):
    kasten, breite, drehung = {**REQUISITEN, **BLUMENKASTEN}[name]
    a = np.asarray(Image.open(quelle).convert("RGB").crop(kasten)).astype(float)
    mag = (a[..., 0] > 170) & (a[..., 1] < 110) & (a[..., 2] > 170)
    rgba = np.dstack([a, (~mag) * 255.0]).astype(np.uint8)
    im = Image.fromarray(rgba, "RGBA")
    if drehung:
        im = im.rotate(drehung, resample=Image.BICUBIC, expand=True)
    h = max(1, round(im.height * breite / im.width))
    klein = im.resize((breite, h), Image.BOX)
    k = np.asarray(klein).astype(float)
    alpha = k[..., 3] > 110
    farbe = Image.fromarray(k[..., :3].astype(np.uint8)).quantize(farben, method=Image.Quantize.MEDIANCUT).convert("RGB")
    out = np.dstack([np.asarray(farbe), alpha * 255]).astype(np.uint8)
    # dunkle Kontur außen, wie bei den Spielfiguren
    rand = ndimage.binary_dilation(alpha) & ~alpha
    out[rand] = (62, 39, 49, 255)
    return Image.fromarray(out, "RGBA")


def im_lampenlicht(teil, licht=(0.92, 0.74, 0.52)):
    """Requisit an das warme, gedämpfte Licht des Geburtstags-Wohnzimmers angleichen."""
    a = np.asarray(teil).astype(float)
    a[..., :3] *= licht
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")


def bild_der_figur(figur, anim="idle", schritt=None, blatt=None):
    m = json.loads((SPIEL / f"daten/figuren/{figur}.json").read_text(encoding="utf-8"))
    w, h = m["bild"]
    a = m["animationen"][anim]
    folge = a.get("folge") or list(range(a.get("bilder", 1)))
    if schritt is None:   # Mitte der Folge: bei Gesten die Pose, nicht das Standbild am Ende
        schritt = len(folge) // 2
    nr = a["von"] + folge[schritt]
    b = Image.open(blatt or SPIEL / f"grafik/figuren/{figur}.png").convert("RGBA")
    spalten = b.width // w
    return b.crop(((nr % spalten) * w, (nr // spalten) * h, (nr % spalten + 1) * w, (nr // spalten + 1) * h))


def setzen(bild, teil, x, y, skala=1.0, spiegeln=False, mitte_unten=True):
    """teil mit der Mitte seiner Unterkante (Fußpunkt der Zelle) auf x, y."""
    if spiegeln:
        teil = teil.transpose(Image.FLIP_LEFT_RIGHT)
    if skala != 1.0:
        teil = teil.resize((max(1, round(teil.width * skala)), max(1, round(teil.height * skala))), Image.NEAREST)
    if mitte_unten:
        bild.alpha_composite(teil, (round(x - teil.width / 2), round(y - teil.height)))
    else:
        bild.alpha_composite(teil, (round(x), round(y)))


def figur(bild, name, x, y, anim="idle", schritt=None, skala=1.0, spiegeln=False):
    setzen(bild, bild_der_figur(name, anim, schritt), x, y, skala, spiegeln)


def hintergrund(name):
    return Image.open(HG / name).convert("RGBA")


def text_mitte(d, xy, text, groesse, farbe):
    f = ImageFont.truetype(str(SCHRIFT), groesse)
    l, t, r, b = d.textbbox((0, 0), text, font=f)
    d.fontmode = "1"
    d.text((xy[0] - (r - l) / 2, xy[1] - (b - t) / 2 - t), text, font=f, fill=farbe)


def sofortbild(szene, unterschrift, ausschnitt):
    """Szene (640×360) im Ausschnitt x0, y0 (576×300) als Sofortbild auf dunklem Grund."""
    x0, y0 = ausschnitt
    foto = szene.crop((x0, y0, x0 + 576, y0 + 300))
    out = Image.new("RGBA", (640, 360), DUNKEL + (255,))
    d = ImageDraw.Draw(out)
    links, oben = 26, 8
    d.rectangle((links + 4, oben + 4, links + 4 + 588, oben + 4 + 344), fill=(12, 10, 20, 255))   # Schatten
    d.rectangle((links, oben, links + 588 - 1, oben + 344 - 1), fill=RAND + (255,))
    out.alpha_composite(foto, (links + 6, oben + 6))
    text_mitte(d, (320, oben + 6 + 300 + 19), unterschrift, 16, (58, 46, 62))
    return out.convert("RGB")


def pixel_liegend(quelle, arbeit):
    """Pose 2 aus PF-P09 (liegend, ein Auge offen) umrechnen; Fell vorher tönen wie in gesten_finale.py."""
    sys.path.insert(0, str(Path(__file__).parent))
    import gesten_finale as gf
    src = Image.open(quelle / "PF-P09_pixel_finale_v2.png").convert("RGB")
    a = np.asarray(src).copy()
    a[:, :560] = (255, 0, 255)   # nur die liegende Katze
    arbeit.mkdir(parents=True, exist_ok=True)
    Image.fromarray(a).save(arbeit / "p09_liegend.png")
    getoent = gf.weiss_toenen(arbeit / "p09_liegend.png", arbeit / "p09_liegend_getoent.png", breit=True)
    env = dict(__import__("os").environ, W4_ARBEIT=str(arbeit))
    r = subprocess.run([sys.executable, str(WURZEL / "tools/grafik_w4/bew_w4.py"), "pixel", "p09l", str(getoent),
                        "--posen", "1", "--folge", "R,1", "--hoehe", "46", "--dick", "0", "--linien", "0.4",
                        "--saett", "1.3", "--probe"], env=env, capture_output=True, text=True)
    stamm = arbeit / "pixel/bewegungen/pixel_p09l"
    if not Path(str(stamm) + ".png").exists():
        raise SystemExit(r.stdout[-500:] + r.stderr[-800:])
    m = json.loads(Path(str(stamm) + ".json").read_text(encoding="utf-8"))
    w, h = m["bild"]
    return Image.open(str(stamm) + ".png").convert("RGBA").crop((w, 0, 2 * w, h))


def main():
    quelle = Path(sys.argv[1] if len(sys.argv) > 1 else "/mnt/project-files/prio1/quellen_031220/finale")
    arbeit = Path(sys.argv[2] if len(sys.argv) > 2 else "/tmp/claude-0/abspann")
    g15 = quelle / "PF-G15_abspann_requisiten.png"
    req = {n: requisit(g15, n) for n in REQUISITEN}
    fotos = {}

    # 1: alle um den Couchtisch; im Fernseher winken Kalle und Flimmer
    s = hintergrund("w0_bg_wohnzimmer_geburtstag_v01.png")
    figur(s, "kalle", 478, 206, "jubel", 6, skala=0.28)
    figur(s, "flimmer", 503, 200, skala=0.5)
    figur(s, "max", 150, 300, "vom_sofa_aufstehen", 0)
    figur(s, "oma", 236, 352, "gabel")
    figur(s, "pixel", 318, 356)
    figur(s, "zeldina_finale", 420, 350, "kuchenteller", spiegeln=True)
    figur(s, "opa", 548, 352, "mehl_lachen", spiegeln=True)
    fotos["1"] = sofortbild(s, "Der Kuchen war keine Lüge.", (32, 40))

    # 2: Zeldina misst die Wand aus, Oma hält das andere Ende
    s = hintergrund("w0_bg_wohnzimmer_geburtstag_v01.png")
    figur(s, "zeldina_finale", 250, 350, "massband")   # das Band halten beide schon in ihren Posen
    figur(s, "oma", 470, 352, "massband", spiegeln=True)
    fotos["2"] = sofortbild(s, "Der Dachboden wäre frei.", (32, 40))

    # 3: Archimedes in Opas Badewanne, Ramses zwischen zwei Kuchenstücken, Hermes zu spät in der Tür
    s = hintergrund("w0_bg_wohnzimmer_geburtstag_v01.png")
    figur(s, "hermes", 584, 300, skala=0.85, spiegeln=True)
    figur(s, "archimedes_handtuch", 170, 330, spiegeln=False)
    setzen(s, req["wanne"], 175, 352)
    setzen(s, req["teller"], 330, 244)
    figur(s, "ramses", 420, 352, "unentschlossen", 3, spiegeln=True)
    fotos["3"] = sofortbild(s, "Heureka. Schon wieder.", (32, 40))

    # 4A: Goblins singen im Treppenhaus mit Silbenschildern, Opa dirigiert mit dem Kochlöffel
    s = hintergrund("w0_bg_treppenhaus_abend_v01.png")
    schild = req["schilder"].copy()
    d = ImageDraw.Draw(schild)
    for silbe, mitte in (("KNUD", (16, 26)), ("DEL", (36, 13)), ("PUDDI", (57, 26))):   # Mitten der drei Tafeln
        text_mitte(d, mitte, silbe, 8, (62, 39, 49))
    setzen(s, schild, 300, 262)
    figur(s, "goblin_1", 230, 350)
    figur(s, "goblin_2", 300, 350)
    figur(s, "goblin_1", 370, 350, spiegeln=True)
    figur(s, "opa", 500, 352, "dirigieren", spiegeln=True)
    fotos["4a"] = sofortbild(s, "Knuddel-Puddi, hau den Teig.", (32, 40))

    # 4B: Grimmzahn inspiziert Opas Backofen, beschwert sich bei Modell 08/15 oder bei Pixel
    for name, andere in (("4b_0815", "modell_0815"), ("4b_pixel", "pixel")):
        s = hintergrund("w0_bg_dachboden_finale2_v01.png")
        figur(s, "grimmzahn", 300, 340, "talk_geste")
        if andere == "pixel":
            figur(s, "pixel", 420, 345, spiegeln=True)
        else:
            figur(s, "modell_0815", 440, 350, "warten", spiegeln=True)
        fotos[name] = sofortbild(s, "Hausmeister unter sich.", (32, 40))

    # 5: Pixel auf Max' leerem Platz, ein Auge offen; auf dem Couchtisch Opas Blumenkasten mit Niesrosen,
    # die auf Waldemars Schlusston aufgehen (5_rosen wird in finale.gd darübergeblendet)
    g16 = quelle / "PF-G16_blumenkasten_niesrosen.png"
    for name, kasten in (("5", "kasten_zu"), ("5_rosen", "kasten_auf")):
        s = hintergrund("w0_bg_wohnzimmer_geburtstag_v01.png")
        setzen(s, pixel_liegend(quelle, arbeit), 150, 248)
        if g16.exists():
            setzen(s, im_lampenlicht(requisit(g16, kasten, 24)), 378, 250)
        fotos[name] = sofortbild(s, "Er holt sie.", (32, 40))

    for k, im in fotos.items():
        im.save(ZIEL / f"abspann_foto_{k}.png")
    print("Abspann-Fotos:", ", ".join(sorted(fotos)))


if __name__ == "__main__":
    main()
