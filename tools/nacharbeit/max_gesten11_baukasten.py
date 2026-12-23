"""Paket P11, zweite Runde (23.12.2026): Max' Gesten im Stehen aus dem Max-Baukasten (max_puppe.py).

Rückmeldung Sebastian 22.12.: In den gezeichneten Gestenposen wurde Max kleiner, die Jeans länger, die Sohlen
blau, das Logo anders und der Pulli kürzer; PixelLab hat nur zwischen diesen Posen übergeblendet. Darum entstehen
diese Gesten jetzt ganz aus dem Stand: Rumpf, Beine, Schuhe und Kopf sind Pixel aus idle 0, gezeichnet werden nur
Arm, Hand und Mimik. Jedes Bild läuft 80 ms; doppelte Bilder stehen nur einmal im Bogen, der Rest steht in „folge“.

Gesten: code_sicht (175), erstarren (176, in der Seitenansicht statt der alten Drehung nach vorn), gedankentrick (177), haende_ansehen (178), hexenschuss (179), hochhalten (181, mit der
Tasse aus der alten Pose), kaugummi (182, Blase gezeichnet), kopf_schuetteln (183).
Hinknien (180) bleibt bei gesten11_pixellab.py (keine Seitenansicht im Stehen).

Aufruf (nach gesten11_pixellab.py): python3 tools/nacharbeit/max_gesten11_baukasten.py [geste ...]
Zieht danach das Käsemann-Blatt nach (kaesemann_nachziehen).
Danach: python3 tools/alles_pruefen.py --erzeugen
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import max_puppe as mp  # noqa: E402
import stufe_c as sc  # noqa: E402
from gesten11_pixellab import Bogen  # noqa: E402

MS = 80
NR = dict(code_sicht=175, erstarren=176, gedankentrick=177, haende_ansehen=178, hexenschuss=179, hochhalten=181, kaugummi=182,
          kopf_schuetteln=183)

mp.F['p'] = (238, 127, 180)
mp.F['P'] = (255, 190, 220)
mp.HAND['faust'] = ((4, 8), -90, """
..oooo...
.ossssoo.
ossossoso
ossosssso
osssssso.
ossssssso
.osssssso
..ossssoo
...ooo...""")
# Tasse in der Faust, aus der alten Pose hochhalten 1 geschnitten; bleibt aufrecht (hw = -90 - a2)
mp.HAND['tasse'] = ((3, 15), -90, """
..........ooooooo....
........oosssssssoo..
........ogsssssssso..
.....oooogsssssssso..
.....oooogsssssssso..
...oooogossssssssso..
..osooogogsssssssso..
.osssssoogsssssssso..
.ossossoogsssssssso..
osssooooogsssssssso..
osssoooooggssssssso..
ossssooooggggggggso..
ossssooooggogoogggo..
ossssoooooooggggggo..
.osssooooooooooooo...""")

RUHE = dict(a1=91, l1=37, a2=88, l2=37, hand='locker', hw=0, hz=0)
FERNR = dict(a1=88, l1=22, a2=60, l2=12, hand='schale', hw=0, hz=0)


def ease(t):
    return t * t * (3 - 2 * t)


GESTEN = {}
# 175 Code-Sicht: Hand an die Schläfe, Augen zusammenkneifen
SCH = dict(nah=dict(a1=-12, l1=29, a2=-118, l2=27, hand='flach', hw=-20, hz=1), auge='halb', neig=-1)
SCH2 = dict(SCH, auge='zu', mund='press')
GESTEN['code_sicht'] = [(dict(), 0, 3), (dict(SCH, auge=''), 5, 1), (SCH, 2, 3), (SCH2, 1, 6), (SCH, 1, 3),
                        (dict(), 6, 3)]


# 176 Erstarren: Schreck, Arme fahren steif aus den Taschen nach unten, Max hält still und zittert leicht
ST = dict(nah=dict(a1=93, l1=34, a2=91, l2=31, hand='locker', hw=0, hz=0), auge='gross', mund='press', kdy=-1)
ZI = dict(ST, neig=0.6, kdy=-1)
GESTEN['erstarren'] = ([(dict(), 0, 2), (dict(auge='gross', mund='o', kdy=-1), 1, 2), (ST, 3, 3)]
                       + [(ZI, 1, 1), (ST, 1, 2)] * 5 + [(ST, 1, 3), (dict(auge='halb'), 5, 2), (dict(), 1, 2)])
# 177 Gedankentrick: offene Hand nach vorn, kleine Wischbewegung
def gt(w):
    return dict(nah=dict(a1=40, l1=31, a2=-12 + w, l2=29, hand='flach', hw=-70 - w, hz=1), auge='halb', neig=-1)


GESTEN['gedankentrick'] = [(dict(), 0, 3), (gt(0), 6, 3), (gt(-10), 4, 1), (gt(6), 5, 1), (gt(-10), 5, 1),
                           (gt(0), 4, 6), (dict(), 6, 3)]
# 178 Hände ansehen (aus der Baukasten-Probe)
NA = dict(a1=75, l1=28, a2=-5, l2=22, hand='schale', hw=0, hz=1)
FE = dict(a1=60, l1=24, a2=-25, l2=16, hand='schale', hw=20, hz=1)
HA = dict(nah=NA, fern=FE, neig=4, auge='unten')
HA2 = dict(HA, nah=dict(NA, a2=-13, hw=8), fern=dict(FE, a2=-17, hw=12), neig=5)
GESTEN['haende_ansehen'] = [(dict(), 0, 3), (HA, 7, 5), (HA2, 4, 3), (HA, 4, 3), (dict(HA, auge='zu'), 1, 1),
                            (HA, 1, 4), (dict(), 7, 3)]
# 179 Hexenschuss: plötzlich Hand ins Kreuz, Grimasse, Nachzucken
RU = dict(a1=127, l1=34, a2=30, l2=20, hand='ruecken', hw=60, hz=1)
HX = dict(nah=RU, mund='schief', auge='zu', neig=-3)
HX2 = dict(nah=dict(RU, a1=131, a2=27), mund='schief', auge='zu', neig=-5)
GESTEN['hexenschuss'] = [(dict(), 0, 3), (dict(auge='gross', mund='o'), 1, 2), (HX, 3, 3), (HX2, 2, 5), (HX, 3, 3),
                         (HX2, 2, 4), (dict(HX, auge=''), 3, 4), (dict(), 6, 3)]
# 181 Hochhalten: Tasse vor die Brust, dann hoch über den Kopf
BR = dict(nah=dict(a1=72, l1=30, a2=-55, l2=24, hand='tasse', hw=-35, hz=1))
HO = dict(nah=dict(a1=-22, l1=31, a2=-68, l2=30, hand='tasse', hw=-8, hz=1), neig=-3, mund='o')
GESTEN['hochhalten'] = [(dict(), 0, 3), (BR, 6, 3), (HO, 6, 12), (BR, 5, 2), (dict(), 6, 3)]
# 182 Kaugummi: kauen, Blase wächst, schrumpft wieder
K0, K1 = dict(), dict(mund='press', neig=1)
KAUEN = [(K1, 1, 2), (K0, 1, 2)] * 3


def bl(r):
    return dict(mund='o', blase=r)


GESTEN['kaugummi'] = ([(dict(), 0, 3)] + KAUEN + [(bl(2), 2, 1), (bl(5), 3, 1), (bl(8), 3, 1), (bl(11), 3, 1),
                                                  (bl(13), 2, 12), (bl(9), 2, 1), (bl(4), 2, 1)] + KAUEN
                      + [(dict(), 1, 3)])
# 183 Kopf schütteln mit abwehrender Hand (aus der Baukasten-Probe)
A = dict(a1=62, l1=30, a2=-42, l2=29, hand='flach', hw=-42, hz=1)


def ab(w, n):
    return dict(nah=dict(A, a2=-42 + w, hw=-42 - w * .3), neig=n, auge='zu')


GESTEN['kopf_schuetteln'] = [(dict(), 0, 3), (dict(nah=A, neig=-2), 6, 3), (ab(-6, -4), 2, 1), (ab(8, 1), 3, 1),
                             (ab(-6, -4), 3, 1), (ab(8, 1), 3, 1), (ab(0, -2), 2, 1), (dict(nah=A, neig=-2), 1, 5),
                             (dict(), 6, 3)]


def blase(c, r):
    if r < 1:
        return c
    cx, cy = 210 + r, 49
    yy, xx = np.mgrid[0:mp.H, 0:mp.W]
    d = np.hypot(xx - cx, yy - cy)
    innen = d <= r - 0.6
    c[innen] = mp.f('p')
    c[(d <= r + 0.4) & ~innen] = mp.f('h')
    if r >= 4:
        hx, hy = cx - r * 0.35, cy - r * 0.45
        c[np.hypot(xx - hx, yy - hy) <= max(1, r * 0.22)] = mp.f('P')
    return c


def zeichnen(p):
    p = dict(p)
    r = p.pop('blase', 0)
    if p.get('nah', {}).get('hand') == 'tasse':   # die Tasse bleibt immer aufrecht
        p['nah'] = dict(p['nah'], hw=-90 - p['nah']['a2'])
    return blase(mp.bild(p), round(r))


def posen(keys):
    """[(Pose, Schritte bis dahin, Haltedauer)] -> Pose je 80-ms-Bild."""
    aus, v = [], None
    for p, n, h in keys:
        if v is not None:
            a, b = dict(v), dict(p)
            for g in ('nah', 'fern'):
                if g in a and g not in b:
                    b[g] = RUHE if g == 'nah' else FERNR
                if g in b and g not in a:
                    a[g] = RUHE if g == 'nah' else FERNR
            if 'blase' in a or 'blase' in b:
                a.setdefault('blase', 0)
                b.setdefault('blase', 0)
            for i in range(1, n):
                aus.append(mp.misch(a, b, ease(i / n)))
        aus += [p] * h
        v = p
    return aus


def bilder(an):
    return [zeichnen(p) for p in posen(GESTEN[an])]


def einbauen(b, an):
    ref = mp.S[151:]
    alle = bilder(an)
    for i, c in enumerate(alle):   # Beine und Schuhe bleiben exakt der Stand (höchstens Ärmelspitzen ragen hinein)
        abw = int((c[151:] != ref).any(-1).sum())
        assert abw <= 3, f"{an} Bild {i}: {abw} Pixel unter Zeile 151 weichen vom Stand ab"
        c[151:] = ref
    eigene, folge = [], []
    for c in alle:
        for k, e in enumerate(eigene):
            if (e == c).all():
                folge.append(k)
                break
        else:
            folge.append(len(eigene))
            eigene.append(c)
    a = b.anim(an)
    for i in range(a["bilder"]):
        b.put(an, i, np.zeros((b.H, b.W, 4), b.im.dtype))
    a["bilder"] = 0
    sc.anhaengen(b, an, eigene)
    a["folge"], a["ms"] = folge, MS
    print(f"max {an} ({NR[an]}): {len(eigene)} Bilder im Bogen, Folge {len(folge)} × {MS} ms = {len(folge) * MS} ms")


def kaesemann_nachziehen():
    """Käsemann-Blatt (Welt 4) neu erzeugen, aber nur für die Gesten aus P11: alle übrigen Bewegungen kommen
    unverändert aus dem Käsemann-Blatt von BASIS (dort teils von Hand nachgeführt; ein voller Neulauf von
    kaesemann.py ergibt schon auf main vier Prüffehler in gezogen, hinknien_dose, aufheben)."""
    import io
    import json
    import subprocess
    from PIL import Image
    sys.path.insert(0, str(mp.R / "tools" / "grafik_w4"))
    import kaesemann
    from gesten11_pixellab import BASIS
    kaesemann.main()

    def git(pfad):
        return subprocess.run(["git", "-C", str(mp.R), "show", f"{BASIS}:{pfad}"], capture_output=True,
                              check=True).stdout
    aj = json.loads(git("game/daten/figuren/max_kaesemann.json"))
    alt = np.asarray(Image.open(io.BytesIO(git("game/grafik/figuren/max_kaesemann.png"))).convert("RGBA"))
    pfad = mp.R / "game/grafik/figuren/max_kaesemann.png"
    nj = json.loads((mp.R / "game/daten/figuren/max_kaesemann.json").read_text(encoding="utf-8"))
    neu = np.array(Image.open(pfad).convert("RGBA"))
    w, h = nj["bild"]
    eigene = set(GESTEN) | {"hinknien_tasse"}
    for an, v in nj["animationen"].items():
        va = aj["animationen"].get(an)
        if an in eigene or va is None or va["bilder"] != v["bilder"]:
            continue
        for i in range(v["bilder"]):
            r, c = divmod(v["von"] + i, nj["spalten"])
            ra, ca = divmod(va["von"] + i, aj["spalten"])
            neu[r * h:(r + 1) * h, c * w:(c + 1) * w] = alt[ra * h:(ra + 1) * h, ca * w:(ca + 1) * w]
    Image.fromarray(neu).save(pfad)


if __name__ == "__main__":
    bogen = Bogen("max")
    for name in GESTEN:
        if len(sys.argv) < 2 or name in sys.argv[1:]:
            einbauen(bogen, name)
    bogen.speichern()
    kaesemann_nachziehen()
