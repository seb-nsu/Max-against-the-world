"""Stufe C, Finale: Pixelkorrekturen und Bildfolgen der Finale-Figuren (offene Funde ab 14.12.2026).

Wird von stufe_c.py geladen (gleicher Bogen-Speicher, gleiche BASIS); jede Korrektur ist eine Funktion nr_<Fundnummer>.
"""
import numpy as np

from scipy import ndimage

import gif_einpassen as gif  # noqa: E402
from stufe_c import bogen, farbe, krumen_weg, umriss_schliessen, quelle, anhaengen  # noqa: F401
from stufe_c_welt3 import (fest_aus, kasten, stand_palette, luecken_aus, x_wie_stand, einsetzen,  # noqa: F401
                           gemini_bild, rig_gang)

OMA_GESTEN = ("arme_verschraenken", "zeigefinger", "haende_huefte", "kuchen_schneiden", "keks_beissen", "massband",
              "gabel")


def nr_1380():
    """oma: Bei reiner Armbewegung rutscht der Rocksaum 5 px tiefer, die Unterschenkel werden kürzer. Unterer
    Rockstreifen samt Schienbeinen und Schuhen aus dem Stand in allen Gesten."""
    b = bogen("oma")
    for an in OMA_GESTEN:
        n = b.anim(an)["bilder"]
        fest_aus(b, an, range(1, n), 0, OMA_SCHNITT, b.W, b.H, von=("idle", 0))


OMA_SCHNITT = 146


def nr_1382():
    """oma gabel 1: Die grüne Handtasche wird braun mit grünen Resten. Taschenfüllung in der Farbe aus massband."""
    b = bogen("oma")
    c = b.get("gabel", 1)
    m = kasten(b.H, b.W, 44, 96, 84, 130) & farbe(c, (58, 32, 28))
    c[m] = (40, 61, 63, 255)
    b.put("gabel", 1, c)


# ---------------------------------------------------------------- Modell 08/15 (Putzroboter)


def nr_1368():
    """walk: Beide Fahrbilder stehen 2 px rechts vom Stand. Am Stand ausrichten."""
    b = bogen("modell_0815")
    from stufe_c import schieben
    for i in range(b.anim("walk")["bilder"]):
        b.put("walk", i, schieben(b.get("walk", i), -2, 0))


def nr_1373():
    """lesen 1: Hose dunkler und gesprenkelt, in 2 wieder flächig. Unterbau (Hose, Räder, Mopp) aus 2."""
    b = bogen("modell_0815")
    fest_aus(b, "lesen", (1,), 0, 150, b.W, b.H, von=("lesen", 2))


def nr_1374():
    """warten 1: körniges dunkleres Zwischenbild an der Hose. Unterbau aus 2 (Umriss deckungsgleich)."""
    b = bogen("modell_0815")
    fest_aus(b, "warten", (1,), 0, 150, b.W, b.H, von=("warten", 2))


def nr_1392():
    """verbeugen 1: gesprenkeltes Blau auf dem Hosenbein. Bein mit Grundton und Schatten aus 2."""
    b = bogen("modell_0815")
    fest_aus(b, "verbeugen", (1,), 0, 165, b.W, b.H, von=("verbeugen", 2))


def nr_1391():
    """arm_drehen: Die ruhende Körperhälfte flimmert (Taschennaht, Falten). Unterbau unterhalb der Hand aus 0 in den
    Bildern mit erhobenem Arm (2, 3); in 1 hängt der Arm tief, dort bleibt das Bild."""
    b = bogen("modell_0815")
    fest_aus(b, "arm_drehen", (2, 3), 0, 182, 118, b.H, von=("arm_drehen", 0))


# ---------------------------------------------------------------- Zeldina im Finale


def nr_1390():
    """abstauben, decke_ansehen, kuchenteller, massband: Unterrock und Stiefel springen bei jeder Geste auf eine
    fast schwarze, gefleckte Fläche. Ab der Raffung die ruhende Vorlage aus dem Stand (Umriss deckungsgleich)."""
    b = bogen("zeldina_finale")
    for an in ("abstauben", "decke_ansehen", "kuchenteller", "massband"):
        fest_aus(b, an, (1,), 0, 146, b.W, b.H, von=("idle", 0))


# ---------------------------------------------------------------- Mutter


def nr_1375():
    """Die grauweißen Turnschuhe bekommen in allen vier Aktionen schwarze Flächen und Kappen. Beim Atmen und Lesen
    (Füße stehen wie im Stand) die Schuhe aus dem Stand, bei den gespreizten Ständen die dunklen Einsätze in den
    Schuhfarben des Stands (Rand zur Luft bleibt Kontur)."""
    b = bogen("mutter")
    fest_aus(b, "durchatmen", (1,), 0, 186, b.W, b.H, von=("idle", 0))
    fest_aus(b, "liste_lesen", range(1, 5), 0, 186, b.W, b.H, von=("idle", 0))
    for an in ("erschrocken", "zettel_hinhalten"):
        c = b.get(an, 1)
        zone = kasten(b.H, b.W, 0, 184, b.W, b.H)
        a = c[..., 3] > 0
        rand = a & ~ndimage.binary_erosion(a, np.ones((3, 3), bool))
        schwarz = zone & farbe(c, (20, 6, 6))
        c[schwarz & rand] = (38, 43, 68, 255)
        c[schwarz & ~rand] = (193, 193, 196, 255)
        c[zone & farbe(c, (34, 4, 31))] = (178, 178, 190, 255)
        b.put(an, 1, c)


def nr_1369():
    """walk: Radkörper und Nabe wechselten zwischen den Fahrbildern die Seite (liest sich als Kippeln). Radzone ab
    Zeile 209 in beiden Bildern aus Bild 0, in Bild 1 nur die helle Nabe des vorderen Rads um 180° gedreht, damit
    sich das Rad sichtbar weiterdreht."""
    b = bogen("modell_0815")
    c0 = b.get("walk", 0)
    c1 = b.get("walk", 1)
    c1[209:] = c0[209:]
    nabe = c0[210:216, 54:62].copy()  # nach nr_1368 (2 px nach links)
    c1[210:216, 54:62] = nabe[::-1, ::-1]
    b.put("walk", 1, c1)


# ---------------------------------------------------------------- Gemini 19.12. (A13/A14, Rohbilder am PC unter
# assets/max/generiert/gemini/finale/stufe-c-2026-12-19, Quellen aus stufe_c_w34_quellen.py)


def nr_1356():
    """Oma kuchen_schneiden (A13): Die Messerspitze senkt sich jetzt in den Kuchen (nur Hand und Messer aus der
    Gemini-Nachmalung; deren Kuchen auf dem Hocker bleibt draußen)."""
    b = bogen("oma")
    b.put("kuchen_schneiden", 1, einsetzen(b.get("kuchen_schneiden", 1), quelle("1356_kuchen"), 70, 80, 118, 124))


def nr_1383():
    """Oma keks_beissen (A13): ganzer runder Keks mit dunklerem Rand vor dem offenen Mund."""
    b = bogen("oma")
    b.put("keks_beissen", 1, einsetzen(b.get("keks_beissen", 1), quelle("1383_keks"), 60, 20, b.W, 80))


def nr_1384():
    """Oma gabel (A13): Gabel mit kurzem hellem Hals und zwei Zinken zwischen Faust und Bissen."""
    b = bogen("oma")
    b.put("gabel", 1, einsetzen(b.get("gabel", 1), quelle("1384_gabel"), 80, 35, b.W, 80))


def nr_1385():
    """Zeldina Finale decke_ansehen (A14): Der Stab sprang in die andere Hand. Jetzt bleibt er in der Hand wie im
    Stand, nach außen gekippt, die andere Hand am Kinn (Gemini, bis über die Stiefel eingesetzt)."""
    b = bogen("zeldina_finale")
    c = einsetzen(b.get("decke_ansehen", 1), quelle("1385_decke"), 0, 0, b.W, 170)
    # Sebastian 19.12.: „hat 3 Arme“. Gemini hatte zwei Hände am Kinn gemalt; der zweite Unterarm (rechts vom
    # nahen, Ellbogen frei vor dem Kleid) wird durch Kleid und Hintergrund aus dem Stand ersetzt.
    m = kasten(b.H, b.W, 81, 58, 94, 90)
    c[m] = b.get("idle", 0)[m]
    b.put("decke_ansehen", 1, c)


def nr_1386():
    """Zeldina Finale kuchenteller (A14): Teller mit hellem Rand links und rechts vom Kuchenstück, etwas vor dem
    Körper."""
    b = bogen("zeldina_finale")
    b.put("kuchenteller", 1, einsetzen(b.get("kuchenteller", 1), quelle("1386_teller"), 50, 72, 100, 92))


def nr_1387():
    """Zeldina Finale abstauben (A14): Die offene Hand liegt tiefer und weiter außen auf der Rockfalte."""
    b = bogen("zeldina_finale")
    b.put("abstauben", 1, einsetzen(b.get("abstauben", 1), quelle("1387_abstauben"), 45, 85, 80, 125))


def nr_1353():
    """Mutter erschrocken 1: Beine und Schuhe wie im Stand (kein Sprung der Füße), Oberkörper mit hochgerissener
    Hand aus dem alten Bild 1. Die Stand-Hand mit Schlüssel wird aus der Jeans genommen, die hängende Hand aus
    Bild 1 darübergelegt."""
    b = bogen("mutter")
    s, e = b.get("idle", 0), b.get("erschrocken", 1)
    jeans = (54, 94, 130)
    schnitt = 111
    unten = s[140:170]
    erlaubt = set(map(tuple, unten[unten[..., 3] > 0][:, :3].tolist()))
    n = s.copy()
    reg = n[schnitt:136, 50:70]
    for y in range(reg.shape[0]):
        for x in range(reg.shape[1]):
            if not reg[y, x, 3]:
                continue
            r, g, bl = (int(v) for v in reg[y, x, :3])
            haut_oder_schluessel = r > 150 or (r + g + bl < 60 and bl < 25) or (r > 60 and bl < 40)
            if haut_oder_schluessel or (r, g, bl) not in erlaubt:
                reg[y, x, :3] = jeans
    n[:schnitt] = e[:schnitt]
    hand = e[schnitt:128, :58]
    jeansfarbe = ((np.abs(hand[..., :3].astype(int) - jeans).sum(-1) < 30)
                  | (np.abs(hand[..., :3].astype(int) - (32, 61, 97)).sum(-1) < 20))
    m = (hand[..., 3] > 0) & ~jeansfarbe
    n[schnitt:128, :58][m] = hand[m]
    b.put("erschrocken", 1, n)
    b.speichern()


def nr_1370():
    """Modell 08/15 arm_drehen 1: der Arm schwingt bis Schulterhöhe nach hinten, bevor er über den Kopf geht
    (der hintere Teil des Kreises fehlte)."""
    gemini_bild("modell_0815", "arm_drehen", 1, "b1370_arm_1")


def nr_1358():
    """Mutter, Gang (Nr 1358–1361): Der Standfuß wanderte ungleich (erst 4 px, dann 12 px je Bild), in 3 und 7
    verschwand der hintere Schuh hinter dem Standbein, die Hand hing still unter dem Ärmel, die Standsohle hob sich
    beim Wechsel. Neu im Lauf-Rig: „zeit_gleich“ (Standfuß 9 px je Bild), „knie_schwung“ 0,3 (freier Fuß hebt sichtbar
    ab), „abrollen“ (Standsohle flach auf einer Linie) und Hand mit vollem Armwinkel des Clips (Faktor 1 statt 0,5)."""
    rig_gang("mutter", "walk", {"zeit_gleich": True, "knie_schwung": 0.3, "abrollen": True,
                                 "arm": {"zone": [105, 127, 18, 44], "faktor": 1.0}})


def _oma_strecken(n, c):
    """Wie Nr 1364: Bild so weit anheben, dass der Dutt auf Standhöhe liegt, und die Unterschenkel um denselben
    Betrag verlängern (Schnitt in Schienbeinhöhe), damit die Sohlen auf dem Boden bleiben."""
    b = bogen("oma")
    d = int(np.nonzero(n[..., 3].any(1))[0].min()) - int(np.nonzero(b.get("idle", 0)[..., 3].any(1))[0].min())
    if d <= 0:
        return n
    hoch = np.zeros_like(n)
    hoch[:-d] = n[d:]
    cut = 165 - d
    out = hoch.copy()
    out[cut + d:] = hoch[cut:hoch.shape[0] - d]
    out[cut:cut + d] = hoch[cut]
    return out


def nr_1362():
    """Oma, Gang (Nr 1362/1363): Die vordere Schuhspitze wanderte beim Belasten 1 px vor statt zurück, in 3 und 7
    war das Spielbein hinter dem Standbein verschwunden. Neu im Lauf-Rig: „zeit_gleich“ und „knie_schwung“ 0,3;
    danach wie bisher angehoben und gestreckt (Nr 1364)."""
    rig_gang("oma", "walk", {"zeit_gleich": True, "knie_schwung": 0.3, **_OMA_BEINE}, nachher=_oma_strecken)


# Runde 7 (Sebastian 19.12. „Omas Beine sind noch nicht so richtig passend, die Bewegung an sich schon“): Im Stand
# sind die Beine 11–12 px breit und die Halbschuhe gut 20 px lang, im Gang waren es 8–9 px und 16 px, das ferne
# Bein wirkte grau. Beine so breit wie im Stand, Halbschuh im Muster so lang und hoch wie im Stand und über dem Bein
# gezeichnet (schuh_vorn), fernes Bein nur leicht abgedunkelt.
_OMA_BEINE = {
    "dicke_ober": 12, "dicke_unter": 11, "dicke_saum": 11, "fern_dunkel": 0.88, "schuh_vorn": True,
    "schuh_muster": {
        "zeilen": [
            "....DDDDD...............",
            "...DMMMMMDDDD...........",
            "..DMMMMMMMLLLDDD........",
            ".DMMMMMMMMMMLLLLDDD.....",
            "DMMMMMMMMMMMMMMLLLLDD...",
            "DMMMMMMMMMMMMMMMMMMMMD..",
            "DMMMMMMMMMMMMMMMMMMMMMD.",
            "DDMMMMMMMMMMMMMMMMMMMMMD",
            ".SSSSSSSSSSSSSSSSSSSSSS.",
        ],
        "farben": {"L": [128, 86, 66], "M": [96, 60, 50], "D": [58, 32, 28], "S": [30, 16, 14]},
        "gelenk": [6, 1],
    },
}


def nr_1366():
    """Zeldina Finale, Gang (Nr 1366): Der freie Arm hing in allen Bildern an derselben Falte, der Oberkörper wirkte
    auf die Beine gesetzt. Neu im Lauf-Rig: Unterarm und Hand pendeln mit dem Armwinkel des Clips (frei werdende
    Stellen in Kleidfarbe), dazu „zeit_gleich“ für einen gleichmäßig wandernden Standfuß. Die Stabhand bleibt ruhig."""
    rig_gang("zeldina_finale", "walk", {
        "zeit_gleich": True,
        "arm": {"zone": [88, 114, 34, 58], "farben": [[236, 188, 155], [180, 128, 107]],
                "fuellen": [[39, 101, 108], [26, 64, 67]], "faktor": 1.0}})


def nr_90024():
    """Zeldina abstauben (Erzähler FI_RUF_NAR_0060: „klopft sich den Staub ab“). Runde 7 (Sebastian 19.12. „kannst du
    den rechten Arm noch etwas als Wischbewegung animieren?“): Die nahe Hand wischt mit flacher Hand über das Kleid,
    Bauch und Oberschenkel im Wechsel (Gemini R3, Posen 1 und 3; Pose 2 hat den Zauberstab verloren). Beim Wischen am
    Oberschenkel steigen kleine graue Staubwölkchen auf, jedes Mal etwas höher."""
    b = bogen("zeldina_finale")
    hell, mittel = (214, 214, 218, 255), (168, 168, 178, 255)

    def wolke(c, x, y, r, f):
        for dy in range(-r, r + 1):
            for dx in range(-r, r + 1):
                if dx * dx + dy * dy <= r * r + 1 and 0 <= y + dy < b.H and 0 <= x + dx < b.W:
                    c[y + dy, x + dx] = f

    st = b.get("abstauben", 0)

    def kopf(c):                               # Gesicht wie im Stand (Gemini änderte Augen und Mund)
        c = c.copy()
        c[:58, 40:92] = st[:58, 40:92]
        return c

    bauch = kopf(krumen_weg(quelle("r7_zeldina_1"), 3))
    bein = kopf(krumen_weg(quelle("r7_zeldina_3"), 3))
    a, bb = bein.copy(), bein.copy()           # Wölkchen gleich neben der wischenden Hand am Oberschenkel
    for x, y, r, f in ((70, 114, 2, hell), (75, 108, 1, mittel), (66, 106, 1, hell)):
        wolke(a, x, y, r, f)
    for x, y, r, f in ((72, 104, 2, mittel), (77, 97, 1, mittel), (68, 99, 1, hell)):
        wolke(bb, x, y, r, f)
    k_bauch, k_a, k_b = anhaengen(b, "abstauben", [bauch, a, bb])
    b.anim("abstauben")["folge"] = [0, 0, k_bauch, k_bauch, k_a, k_a, k_bauch, k_bauch, k_b, k_b, k_bauch, k_bauch,
                                    k_a, k_b, 0, 0]

def nr_90025():
    """Zeldina kuchenteller (Sebastian 19.12. „hat sie den plötzlich in der Hand?“): Sie greift erst nach hinten und
    nimmt den Teller entgegen (Gemini C7, Kopf aus dem Stand), dann hält sie ihn vor sich; am Ende reicht sie ihn
    auf demselben Weg zurück."""
    b = bogen("zeldina_finale")
    g = quelle("c7_kuchen_greifen").copy()
    st = b.get("idle", 0)
    g[:44, 40:100] = st[:44, 40:100]  # Kopf (der Stab rechts davon bleibt aus der Gemini-Pose)
    (k,) = anhaengen(b, "kuchenteller", [g])
    b.anim("kuchenteller")["folge"] = [0, k, k, k, 1, 1, 1, 1, 1, k, k, 0, 0]


# ---------------------------------------------------------------- D5 (ChatGPT-Rückmeldung 12.2–12.4, 20.12.)
# Bewegungen aus Sebastians Gemini-Chat-GIFs (Projektordner d5-gif-vorlagen-2026-12-20/gifs/), mit
# gif_einpassen.py auf die Zellgröße gebracht (Maßstab über den Stand, IoU 0,93–0,96). Hier bewegt sich die
# ganze Figur, deshalb ganze GIF-Bilder (Palette der Figur), Außenrand in der Konturfarbe des Stands.


def _d5_bilder(fid, quelle_name, nummern, bezug=("idle", 0), mindest=6, farben_aus=()):
    """GIF-Zellen bereinigen. Farben nur aus dem Stand und den alten Bildern der Bewegung (farben_aus), damit
    der Magenta-Saum des GIFs nicht als Rot oder Pink in der Figur landet."""
    b = bogen(fid)
    rf = gif.randfarbe(b.get(*bezug))
    q = gif.streifen(quelle_name, b.W)
    vorl = [b.get(*bezug)] + [b.get(an, i) for an, i in farben_aus]
    pal = np.unique(np.concatenate([v[v[..., 3] > 0][:, :3] for v in vorl]), axis=0).astype(int)
    aus = []
    for i in nummern:
        c = q[i].copy()
        r, g, bl = (c[..., k].astype(int) for k in range(3))
        c[(r > 190) & (bl > 150) & (g < 150)] = 0          # Magenta-Reste aus dem GIF-Hintergrund
        m = c[..., 3] > 0
        px = c[m][:, :3].astype(int)
        nah = np.argmin(((px[:, None, :] - pal[None]) ** 2).sum(-1), 1)
        c[m, :3] = pal[nah]
        c = gif.kleinteile_weg(c, mindest)
        aus.append(gif.saum(c, rf, np.ones(c.shape[:2], bool)))
    return aus


def _pixel_ohren(c, alt):
    """Gemini hat im Katzen-GIF die Ohren am oberen Rand abgeschnitten (Sebastian 20.12. 10:18): Ohren aus dem
    alten Bild 0 (Zeilen 2–5) über die flache Kopfkante setzen, links an die linke, rechts an die rechte Kopfkante."""
    c = c.copy()
    m = c[..., 3] > 0
    t = int(np.nonzero(m.any(1))[0].min())
    xs = np.nonzero(m[t])[0]
    for blk, x0 in ((alt[2:6, 69:78], xs.min() - 2), (alt[2:6, 78:88], xs.max() - 8)):
        for yy in range(blk.shape[0]):
            for xx in range(blk.shape[1]):
                y, xn = t - 4 + yy, x0 + xx
                if blk[yy, xx, 3] and y >= 0 and c[y, xn, 3] == 0:
                    c[y, xn] = blk[yy, xx]
    return c


def nr_90031():
    """D5 Zappmann aufstehen (welt_4.gd, vom Sofa): vorher 3 Zwischenbilder. Jetzt sitzt er (altes Bild 1),
    steckt die Fernbedienung ins Holster, Hände auf die Knie, drückt sich hoch, zupft das Sakko, öffnet die Arme
    (GIF-Bilder 10–22), am Ende das alte Bild 0."""
    b = bogen("zappmann")
    # GIF 0–9 sind am linken Rand abgeschnitten (Rücken gerade, Sebastian 20.12. 10:18), deshalb erst ab 10
    bilder = _d5_bilder("zappmann", "d5_zappmann_aufstehen", range(10, 23),
                        farben_aus=[("aufstehen", i) for i in range(5)])
    neu = anhaengen(b, "aufstehen", bilder)
    a = b.anim("aufstehen")
    a["ms"] = 100
    a["folge"] = [1, 1, 1] + list(neu) + [0, 0]


def nr_90032():
    """D5 Max teig_gesicht (FI_RAET_NAR_0350, halten_mit 2,5 s): vorher nur Stand → Teigbild. Den Schwall zeigt
    der Effekt effekt_teig, deshalb ab GIF-Bild 9: Arme fliegen hoch, Teig spritzt ab, Arme sinken, Teig tropft
    (bis Bild 29, das letzte bleibt bis zum Ende der 2,5 s stehen)."""
    b = bogen("max")
    neu = anhaengen(b, "teig_gesicht", _d5_bilder("max", "d5_max_teig", range(9, 30), mindest=4,
                                                        farben_aus=[("teig_gesicht", 1)]))
    a = b.anim("teig_gesicht")
    a["ms"] = 110
    a["folge"] = [0] + list(neu)


def nr_90033():
    """D5 Pixel vom_schrank_fallen (finale.gd _pixel_faellt): vorher 4 Bilder. Jetzt Schreck, Pfoten rudern
    (0,8 s, noch oben), Fall mit gespreizten Beinen, Aufprall und Liegen. Die Bewegung nach unten macht
    finale.gd erst nach dem Rudern (Tween mit Wartezeit)."""
    b = bogen("pixel")
    # GIF 3–7 (Rudern) zeichnet Gemini mit Bewegungsbögen und vier bis sechs verwischten Vorderpfoten: weg.
    # Stattdessen rudern die Pfoten über GIF 1 und 2 im Wechsel, dann Fall (8–13) und Landen (14–22).
    bilder = _d5_bilder("pixel", "d5_pixel_sturz", [0, 1, 2] + list(range(8, 23)), bezug=("vom_schrank_fallen", 0),
                        farben_aus=[("vom_schrank_fallen", i) for i in range(1, 4)] + [("idle", 0)])
    alt = b.get("vom_schrank_fallen", 0)
    bilder[:3] = [_pixel_ohren(c, alt) for c in bilder[:3]]
    neu = anhaengen(b, "vom_schrank_fallen", bilder)
    a = b.anim("vom_schrank_fallen")
    a["ms"] = 100
    a["folge"] = [neu[0], neu[0], neu[1], neu[2], neu[1], neu[2], neu[1], neu[2]] + list(neu[3:])
