"""Funde der Animationsprüfung vom 24.12.2026 auf main, die ohne neue Bilder gehen (wiederholbar).

Bericht und Liste: Projektordner animation-pruefung-2026-12-24 (alle-befunde-2.xlsx, Stand „main“). Jede Funktion
ändert nur ihre Animation und prüft vorher, ob die Änderung schon drin ist; ein zweiter Lauf meldet „unverändert“.

- alwin/ruehren: Der Kessel war mit ins Sprite gemalt, im Klassenzimmer stand dadurch ein zweiter vor dem gemalten.
  Kessel und der Teil der Kelle unterhalb des gemalten Kesselrands sind weg; die Kelle taucht in den gemalten Kessel.
  Bild 2 (Stampfer statt Kelle) ist aus der Folge genommen.
- humbert/keller: Den abgestellten Krug zeigten Bild 3–9 rund 15 Punkte über dem Regal vor dem Fonduetopf. Er sitzt
  jetzt auf dem Regal (in der Taverne bei y 176).
- grimmzahn/talk_geste: Das Streikschild war leer und heller, die Hose dunkelbraun statt rotbraun. Schrift (die zwei
  Zeilen aus dem Stand), Papierfarbe mit hellem Rand oben/links und Hosenfarbe kommen aus dem Stand.
- nebet/ruehren: kein Blattfix; Nebet steht in tools/layout/welt-2.yaml und im tscn 30 px weiter rechts, damit die Kelle im Topf rührt.
- opa_hologramm/talk: Der Mundfleck saß auf der Wange in Augenhöhe und blinkte wie ein Auge. Er sitzt jetzt am Profil
  über dem Kinn; an der alten Stelle steht wieder die Wange aus dem Stand.
- schmied/haemmern (Stufe B): kein Blattfix; der Schmied steht 10 px tiefer (Layout und tscn), Zange und Hufeisen
  liegen auf dem Amboss, statt rund 9 Punkte darüber zu schweben.
- herr_vier haende_zeigen, kochen_strahlend, vier_finger (Stufe B): blaugrauer Hals in Bild 2 wird Hautschatten.
- sicherheitsmann/talk, sitcom_vater/talk_leer (Stufe B): Der Mundfleck saß am Kieferwinkel bzw. unter dem Auge. Er
  wandert an die Mundlinie am Profil; an der alten Stelle steht das geschlossene Bild.

Aufruf: python3 tools/nacharbeit/vollpruefung_main.py
"""
import json
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]


class Blatt:
    def __init__(self, fid):
        self.fid = fid
        self.pj = R / f"game/daten/figuren/{fid}.json"
        self.pp = R / f"game/grafik/figuren/{fid}.png"
        self.d = json.loads(self.pj.read_text(encoding="utf-8"))
        self.W, self.H = self.d["bild"]
        self.a = np.asarray(Image.open(self.pp).convert("RGBA")).copy()
        self.sp = self.d.get("spalten") or self.a.shape[1] // self.W
        self.png_neu = False
        self.json_neu = False

    def anim(self, name):
        return self.d["animationen"][name]

    def bilder(self, name):
        a = self.anim(name)
        return [a["von"] + k for k in range(a["bilder"])]

    def zelle(self, i):
        y, x = (i // self.sp) * self.H, (i % self.sp) * self.W
        return self.a[y:y + self.H, x:x + self.W]

    def setzen(self, i, neu):
        z = self.zelle(i)
        if not np.array_equal(z, neu):
            z[...] = neu
            self.png_neu = True

    def setze_anim(self, name, schluessel, wert):
        a = self.anim(name)
        if a.get(schluessel) != wert:
            a[schluessel] = wert
            self.json_neu = True

    def speichern(self):
        if self.png_neu:
            Image.fromarray(self.a).save(self.pp)
        if self.json_neu:
            self.pj.write_text(json.dumps(self.d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        geaendert = self.png_neu or self.json_neu
        print(f"{self.fid}: {'geändert' if geaendert else 'unverändert'}")
        return geaendert


def farbe(c, *farben, tol=4):
    m = np.zeros(c.shape[:2], bool)
    for f in farben:
        m |= (c[..., 3] > 0) & (np.abs(c[..., :3].astype(int) - f).sum(2) < tol)
    return m


# ---------------------------------------------------------------- Alwin
KESSEL = [(58, 68, 102), (62, 39, 49), (24, 20, 37), (38, 43, 68), (184, 111, 80)]
# Gemalter Kesselrand im Klassenzimmer bei y 177 (Alwin bei 248,245, Größe 0,75): Blattzeile 215 + (177-245)/0,75
ALWIN_RAND = 124
ALWIN_KESSEL_X = 108   # rechts davon steht im Blatt nur der Kessel (Hände und Schuhe enden vorher)
ALWIN_KELLE_X = 118


def alwin():
    b = Blatt("alwin")
    for i in b.bilder("ruehren"):
        c = b.zelle(i).copy()
        h = c.shape[0]
        ys, xs = np.mgrid[0:h, 0:c.shape[1]]
        weg = farbe(c, *KESSEL) & (xs >= ALWIN_KESSEL_X) & (ys >= ALWIN_RAND + 6)
        weg |= (c[..., 3] > 0) & (xs >= ALWIN_KELLE_X) & (ys >= ALWIN_RAND)
        c[weg] = 0
        b.setzen(i, c)
    # Bild 2 zeigt statt der Kelle einen Stampfer mit Holzgriff: aus der Folge nehmen
    b.setze_anim("ruehren", "folge", [0, 1, 3, 4, 5, 6, 7])
    b.speichern()


# ---------------------------------------------------------------- Humbert
# Humbert in der Taverne bei 150,232, Größe 0,82; Regal vor dem Fonduetopf bei y 176 = Blattzeile 207 + (176-232)/0,82 ≈ 139
HUMBERT_KRUG_X = 160       # rechts davon steht im Blatt nur der abgestellte Krug
HUMBERT_REGAL = 139


def humbert():
    b = Blatt("humbert")
    for i in b.bilder("keller")[3:]:
        c = b.zelle(i).copy()
        teile, n = ndimage.label(c[..., 3] > 0)
        for k, (sy, sx) in enumerate(ndimage.find_objects(teile), 1):
            if sx.start < HUMBERT_KRUG_X or sy.stop - sy.start > 40:
                continue   # nur der freistehende Krug, nicht Humbert selbst
            dy = HUMBERT_REGAL - sy.stop
            if dy:
                m = teile == k
                px = c[m].copy()
                c[m] = 0
                yy, xx = np.nonzero(m)
                c[yy + dy, xx] = px
        b.setzen(i, c)
    b.speichern()


# ---------------------------------------------------------------- Grimmzahn
PAPIER_HELL, PAPIER = (234, 212, 170), (214, 198, 160)
SCHRIFT = (74, 52, 48)
HOSE_ALT, HOSE = (74, 52, 48), (115, 62, 57)
GRIMM_SCHRIFT = (34, 56, 85, 123)   # Zeilen/Spalten der Schrift auf dem Schild im Stand (Zelle 0)
GRIMM_BEINE = 118                    # ab hier Hose und Stiefel


def grimmzahn():
    b = Blatt("grimmzahn")
    y0, y1, x0, x1 = GRIMM_SCHRIFT
    st = b.zelle(b.anim("idle")["von"])
    schrift = farbe(st[y0:y1, x0:x1], SCHRIFT)
    sy, sx = np.nonzero(schrift)
    sy, sx = sy - (sy.min() + sy.max()) // 2, sx - (sx.min() + sx.max()) // 2
    for i in b.bilder("talk_geste"):
        c = b.zelle(i).copy()
        papier = farbe(c, PAPIER_HELL, PAPIER)
        teile, n = ndimage.label(papier)
        if not n:
            continue
        k = int(np.argmax(ndimage.sum(papier, teile, range(1, n + 1)))) + 1
        schild = ndimage.binary_fill_holes(teile == k)   # Löcher = Schrift aus einem früheren Lauf
        # Papier wie im Stand: innen dunkler, an Ober- und Linkskante ein heller Rand
        rand = schild & ~(np.roll(schild, 1, 0) & np.roll(schild, 1, 1))
        c[schild & ~rand, :3] = PAPIER
        c[rand, :3] = PAPIER_HELL
        ys, xs = np.nonzero(schild)
        my, mx = (ys.min() + ys.max()) // 2, (xs.min() + xs.max()) // 2
        ty, tx = sy + my, sx + mx
        ok = schild[np.clip(ty, 0, c.shape[0] - 1), np.clip(tx, 0, c.shape[1] - 1)]
        c[ty[ok], tx[ok], :3] = SCHRIFT
        beine = farbe(c, HOSE_ALT)
        beine[:GRIMM_BEINE] = False
        c[beine, :3] = HOSE
        b.setzen(i, c)
    b.speichern()


# ---------------------------------------------------------------- Opa-Hologramm
MUND = (62, 39, 49)
HOLO_VERSATZ = (5, 5)        # Zeilen, Spalten: von der Wange an den Mund am Profil
HOLO_WANGE = (24, 31, 29, 36)  # Bereich, in dem der falsche Fleck lag (Zeilen, Spalten)


def opa_hologramm():
    b = Blatt("opa_hologramm")
    st = b.zelle(b.anim("idle")["von"])
    y0, y1, x0, x1 = HOLO_WANGE
    dy, dx = HOLO_VERSATZ
    for i in b.bilder("talk"):
        c = b.zelle(i).copy()
        fleck = farbe(c, MUND)
        fleck[:y0] = fleck[y1:] = False
        fleck[:, :x0] = fleck[:, x1:] = False
        if not fleck.any():
            continue   # schon versetzt
        ys, xs = np.nonzero(fleck)
        c[ys, xs] = st[ys, xs]
        ziel = (ys + dy, xs + dx)
        ok = c[ziel][:, 3] > 0
        c[ziel[0][ok], ziel[1][ok], :3] = MUND
        b.setzen(i, c)
    b.speichern()


# ---------------------------------------------------------------- Mundflecken (Stufe B)
# (Figur, Animation, [(Redebild, geschlossenes Bild derselben Haltung)], Versatz Zeilen/Spalten, alter Kasten y0,y1,x0,x1)
MUND_VERSETZEN = [
    ("sicherheitsmann", "talk", [(1, 0), (2, 0), (4, 3), (5, 3)], (-7, 8), (33, 40, 98, 106)),
    ("sitcom_vater", "talk_leer", [(1, 0), (2, 0), (4, 3), (5, 3)], (7, 5), (24, 30, 78, 86)),
]


def mund_versetzen():
    for fid, anim, paare, (dy, dx), (y0, y1, x0, x1) in MUND_VERSETZEN:
        b = Blatt(fid)
        von = b.anim(anim)["von"]
        for j, r in paare:
            c, zu = b.zelle(von + j), b.zelle(von + r)
            d = np.abs(c.astype(int) - zu.astype(int)).sum(2) > 0
            ys, xs = np.nonzero(d)
            if not len(ys) or ys.min() < y0 or ys.max() >= y1 or xs.min() < x0 or xs.max() >= x1:
                continue   # schon versetzt (oder nichts zu tun)
            neu = zu.copy()
            ok = neu[ys + dy, xs + dx, 3] > 0
            neu[ys[ok] + dy, xs[ok] + dx] = c[ys[ok], xs[ok]]
            b.setzen(von + j, neu)
        b.speichern()


# ---------------------------------------------------------------- Herr Vier (Stufe B)
# In Bild 2 von haende_zeigen, kochen_strahlend und vier_finger ist der Hautschatten an Hals und Ohr blaugrau gefüllt.
VIER_BLAUGRAU, VIER_HAUTSCHATTEN = (123, 128, 150), (188, 129, 121)
VIER_KOPF = (25, 60, 60)   # Zeilen von Ohr und Hals, rechts davon (Spalte 60) hängt die Kelle


def herr_vier():
    b = Blatt("herr_vier")
    for anim in ("haende_zeigen", "kochen_strahlend", "vier_finger"):
        i = b.bilder(anim)[2]
        c = b.zelle(i).copy()
        m = farbe(c, VIER_BLAUGRAU, tol=30)   # auch die gemischten Töne daneben
        m[:VIER_KOPF[0]] = m[VIER_KOPF[1]:] = False
        m[:, VIER_KOPF[2]:] = False
        c[m, :3] = VIER_HAUTSCHATTEN
        # dunkelblaue Striche mitten im Hals (Nachbarn überwiegend Hautschatten) ebenso
        schatten = farbe(c, VIER_HAUTSCHATTEN, tol=1)
        strich = farbe(c, (38, 43, 68), tol=1) & (ndimage.uniform_filter(schatten.astype(float), 3) >= 4 / 9)
        strich[:VIER_KOPF[0]] = strich[VIER_KOPF[1]:] = False
        strich[:, VIER_KOPF[2]:] = False
        c[strich, :3] = VIER_HAUTSCHATTEN
        b.setzen(i, c)
    b.speichern()


def main():
    alwin()
    humbert()
    grimmzahn()
    opa_hologramm()
    mund_versetzen()
    herr_vier()


if __name__ == "__main__":
    main()
