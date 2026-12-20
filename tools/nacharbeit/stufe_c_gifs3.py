"""GIF-Paket 3 (Liste Nr. 23–33 und 109 aus gif-vorlagen-2026-12-20/liste.md): Bewegungen aus Sebastians
Gemini-Chat-GIFs vom 20.12.2026, mit gif3_quellen.py eingepasst (Quellen g3_<name>.png).

Wird von stufe_c.py geladen. Farben wie im GIF (Palette des ganzen Bogens, kein Umfärben auf den Stand, Lehre aus
Schmidts Gang); hier nur Magenta-Saum schälen, Krümel weg und den Außenrand in der Konturfarbe des Stands.
Nummern nr_93<Listennummer>.
"""
import numpy as np

import gif_einpassen as gif  # noqa: E402
import gemini_einpassen as ge  # noqa: E402
from PIL import Image
from stufe_c import bogen, anhaengen, schieben  # noqa: F401
from stufe_c_welt3 import breiter, x_wie_stand, kopf_x, _schmidt_magenta_rand_weg  # noqa: F401
from gif3_quellen import BREITE


def _bilder(fid, name, nummern, mindest=6, bezug=("idle", 0)):
    b = bogen(fid)
    if name in BREITE and b.W < BREITE[name]:
        breiter(b, BREITE[name])
        _umbrechen(b)
    rf = gif.randfarbe(b.get(*bezug))
    q = gif.streifen(f"g3_{name}", np.asarray(Image.open(ge.ZIEL / f"g3_{name}.png")).shape[1] // 30)
    aus = []
    for i in nummern:
        c = np.zeros((b.H, b.W, 4), np.uint8)            # Quelle schmaler als der (verbreiterte) Bogen: mittig
        pad = (b.W - q[i].shape[1]) // 2
        c[:, pad:pad + q[i].shape[1]] = q[i]
        _schmidt_magenta_rand_weg(c)
        c = gif.kleinteile_weg(c, mindest)
        aus.append(gif.saum(c, rf, np.ones(c.shape[:2], bool)))
    return aus


TEXTUR_MAX = 16384


def _umbrechen(b):
    """Breiter Bogen über der Texturgrenze (16384 px): weniger Spalten, mehr Zeilen; die Bildnummern bleiben."""
    sp = TEXTUR_MAX // b.W
    if b.sp <= sp:
        return
    n = b.sp * (b.im.shape[0] // b.H)
    zellen = [b.im[(k // b.sp) * b.H:(k // b.sp + 1) * b.H, (k % b.sp) * b.W:(k % b.sp + 1) * b.W] for k in range(n)]
    n = min(n, max(v["von"] + v["bilder"] for v in b.d["animationen"].values()))
    neu = np.zeros((-(-n // sp) * b.H, sp * b.W, 4), np.uint8)
    for k in range(n):
        neu[(k // sp) * b.H:(k // sp + 1) * b.H, (k % sp) * b.W:(k % sp + 1) * b.W] = zellen[k]
    b.im, b.orig, b.sp = neu, np.zeros_like(neu), sp
    b.d["spalten"] = sp


def _ersetzen(b, an, neu):
    """Bewegung besteht danach genau aus den neuen Bildern (alte Zellen leer)."""
    a = b.anim(an)
    alt_n = a["bilder"]
    anhaengen(b, an, neu)
    leer = np.zeros_like(neu[0])
    for i in range(alt_n + len(neu)):
        b.put(an, i, neu[i] if i < len(neu) else leer)
    a["bilder"] = len(neu)
    a.pop("folge", None)


def _gang(fid, an, name, von, n, ms):
    b = bogen(fid)
    _ersetzen(b, an, _bilder(fid, name, range(von, von + n)))
    b.anim(an)["ms"] = ms
    x_wie_stand(b, an)


def nr_93023():
    """23 oma walk: Rock steif, Füße kaum zu sehen (8 Bilder). GIF wiederholt sich nach 15 Bildern (14–28)."""
    _gang("oma", "walk", "oma_walk", 14, 15, 80)


def nr_93109():
    """109 opa walk: Oberkörper und Arm starr, Hand unter der Jacke. GIF-Schleife 19 Bilder (3–21), Arme pendeln."""
    _gang("opa", "walk", "opa_walk", 3, 19, 56)


def nr_93031():
    """31 xxl_ziege gehen: Beine bewegten sich kaum, die Ziege glitt. GIF-Schleife 10 Bilder (10–19)."""
    _gang("xxl_ziege", "gehen", "ziege_gehen", 10, 10, 110)


def nr_93027():
    """27 pixel kriechen: nur 4 Bilder zu 140 ms. GIF-Schleife 8 Bilder (16–23)."""
    b = bogen("pixel")
    _ersetzen(b, "kriechen", _bilder("pixel", "pixel_kriechen", range(16, 24), mindest=4, bezug=("kriechen", 0)))
    b.anim("kriechen")["ms"] = 90


def nr_93030():
    """30 wonder_wilma joggen (Geste und zugleich ihr Gang): nur 2 Bilder. GIF-Schleife 8 Bilder (14–21), als Geste
    zwei Runden."""
    b = bogen("wonder_wilma")
    _ersetzen(b, "joggen", _bilder("wonder_wilma", "wilma_joggen", range(14, 22)))
    a = b.anim("joggen")
    a["ms"] = 80
    a["folge"] = list(range(8)) * 2
    x_wie_stand(b, "joggen")


def nr_93024():
    """24 opa suchen (FI_RAET_OPA_0080): Stehen, Bücken, Vierfüßler in 3 Posen. Jetzt geht er im GIF in die Knie, sucht
    auf allen vieren und steht auf demselben Weg wieder auf. Die Hocke ragt nach links: Zelle 228 breit."""
    b = bogen("opa")
    _ersetzen(b, "suchen", _bilder("opa", "opa_suchen", range(30)))
    a = b.anim("suchen")
    a["ms"] = 80
    a["folge"] = list(range(30)) + list(range(11, -1, -1))


def nr_93025():
    """25 pixel ohrfeige (W3_SOFA, vor der Zeile): Ducken, Sprung mit ausgestreckter Pfote, Landen, zurück in den Sitz
    (GIF-Bild 29 gleicht Bild 0)."""
    b = bogen("pixel")
    _ersetzen(b, "ohrfeige", _bilder("pixel", "pixel_ohrfeige", range(3, 30), mindest=4))
    b.anim("ohrfeige")["ms"] = 75


def nr_93026():
    """26 pixel hebel: Aus dem Sitz aufrichten und mit beiden Pfoten nach oben greifen, dann wieder hinsetzen."""
    b = bogen("pixel")
    _ersetzen(b, "hebel", _bilder("pixel", "pixel_hebel", range(30), mindest=4))
    a = b.anim("hebel")
    a["ms"] = 70
    a["folge"] = list(range(30)) + [29] * 4 + list(range(28, -1, -2))


def nr_93028():
    """28 pixel drehbuch_stibitzen (W4_VERH_PIX_0200): Zum Drehbuch beugen, ins Maul nehmen, mit dem Buch davontrotten."""
    b = bogen("pixel")
    _ersetzen(b, "drehbuch_stibitzen", _bilder("pixel", "pixel_stibitzen", range(30), mindest=4))
    b.anim("drehbuch_stibitzen")["ms"] = 90


def nr_93029():
    """29 pixel hoodie_ziehen (W4_STUD_PIX_0120): Vorbeugen, in den Hoodie beißen, sich nach hinten stemmen und ziehen;
    danach loslassen und zurück in den Sitz. Der Hoodie läuft zum Zellrand (dort sitzt Max)."""
    b = bogen("pixel")
    _ersetzen(b, "hoodie_ziehen", _bilder("pixel", "pixel_hoodie", range(30), mindest=4))
    a = b.anim("hoodie_ziehen")
    a["ms"] = 90
    a["folge"] = list(range(30)) + list(range(14, -1, -2))


def nr_93032():
    """32 zappmann hinsetzen (aufs Sofa, danach Ruhe „sitzen“): Arme sinken, er geht in die Knie und setzt sich.
    Das erste GIF-Bild steht wie der Stand; das letzte wird so verschoben, dass sich seine Figur am besten mit „sitzen“
    deckt (Sitzfläche auf dem Sofa). Dazwischen wächst die Verschiebung gleichmäßig (kein Sprung am Anfang/Ende)."""
    b = bogen("zappmann")
    neu = _bilder("zappmann", "zappmann_hinsetzen", range(30))
    ziel = b.get("sitzen", 1)[..., 3] > 0
    best = (-1, 0, 0)
    for dy in range(-20, 21):
        for dx in range(-40, 41, 2):
            m = schieben(neu[-1], dx, dy)[..., 3] > 0
            iou = (m & ziel).sum() / max(1, (m | ziel).sum())
            if iou > best[0]:
                best = (iou, dx, dy)
    _, dx, dy = best
    n = len(neu) - 1
    _ersetzen(b, "hinsetzen", [schieben(c, round(dx * i / n), round(dy * i / n)) for i, c in enumerate(neu)])
    b.anim("hinsetzen")["ms"] = 80


def nr_93033():
    """33 aegypter schulterzucken: 2 Posen. Jetzt Arme lösen, Schultern hoch, Hände öffnen, wieder verschränken."""
    b = bogen("aegypter")
    _ersetzen(b, "schulterzucken", _bilder("aegypter", "aegypter_zucken", range(30)))
    b.anim("schulterzucken")["ms"] = 70
