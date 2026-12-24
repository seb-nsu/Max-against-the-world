"""Seitengang aus dem Stand-Sprite, Schrittmuster nach einer Bewegungsvorlage (Verfahren vom 14.12.2026).

Anders als bein_rig.py (Winkel aus einem Meshy-Clip, Beine als abgetastete Kapseln, Schuh grob gedreht):
- Die Fußbahn ist fest vorgegeben: Standfuß wandert gleichmäßig nach hinten (kein Rutschen), Fersenaufsatz,
  Abrollen über die Spitze, Schwungbein hebt hinten ab. Das Muster stammt aus Sebastians Gemini-GIF
  (/mnt/project-files/seitengang-max-2026-12-14/), übertragen auf die Proportionen des Sprites.
- Knie über zwei Gelenke (IK) aus Hüfte und Knöchel, Knie zeigt nach vorn.
- Hose wird je Ausgabepixel aus dem Querprofil des Stands gefärbt (Umriss, Naht, Schattenlinie, Umschlag),
  dadurch keine Drehfehler in den Beinen.
- Der Schuh ist der gezeichnete Stand-Schuh; geneigt wird er mit RotSprite (3× Scale2x, drehen, abtasten).
- Rumpf = Stand ohne Beine, wippt um die Hüfthöhe.

Aufruf:  python3 tools/lauf_rig/seitengang.py tools/lauf_rig/figuren/<id>/seitengang.json <ausgabeordner>
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage


def scale2x(a):
    """EPX/Scale2x auf einem RGBA-Feld (H, W, 4)."""
    h, w = a.shape[:2]
    p = np.pad(a, ((1, 1), (1, 1), (0, 0)), mode="edge")
    B, D, E, F, H = p[:-2, 1:-1], p[1:-1, :-2], p[1:-1, 1:-1], p[1:-1, 2:], p[2:, 1:-1]

    def gl(x, y):
        return (x == y).all(-1)

    out = np.zeros((h * 2, w * 2, 4), a.dtype)
    bed = ~gl(B, H) & ~gl(D, F)
    e0 = np.where((bed & gl(D, B))[..., None], D, E)
    e1 = np.where((bed & gl(B, F))[..., None], F, E)
    e2 = np.where((bed & gl(D, H))[..., None], D, E)
    e3 = np.where((bed & gl(H, F))[..., None], F, E)
    out[0::2, 0::2], out[0::2, 1::2], out[1::2, 0::2], out[1::2, 1::2] = e0, e1, e2, e3
    return out


def rotsprite(a, grad, anker):
    """Dreht ein Pixelbild um `anker` (x, y) gegen den Uhrzeigersinn (Bildschirm: positiv = Spitze hoch,
    wenn die Spitze rechts liegt). Gibt Bild und neue Ankerlage zurück (Ausgabe groß genug, Anker mittig)."""
    if abs(grad) < 0.5:
        return a.copy(), anker
    g = a
    for _ in range(3):
        g = scale2x(g)
    S = 8
    h, w = a.shape[:2]
    R = int(math.ceil(math.hypot(max(anker[0], w - anker[0]), max(anker[1], h - anker[1])))) + 2
    n = 2 * R + 1
    t = math.radians(grad)
    c, s = math.cos(t), math.sin(t)
    out = np.zeros((n, n, 4), np.uint8)
    yy, xx = np.mgrid[0:n, 0:n]
    dx = xx - R
    dy = yy - R
    # Bildschirmkoordinaten: y nach unten; Drehung gegen den Uhrzeigersinn um grad
    sx = c * dx - s * dy
    sy = s * dx + c * dy
    gx = np.floor((anker[0] + 0.5 + sx) * S).astype(int)
    gy = np.floor((anker[1] + 0.5 + sy) * S).astype(int)
    ok = (gx >= 0) & (gy >= 0) & (gx < w * S) & (gy < h * S)
    out[ok] = g[gy[ok], gx[ok]]
    return out, (R, R)


def farbe(f):
    return np.array(list(f) + [255], np.uint8)


def ik(hx, hy, ax, ay, l1, l2):
    """Knie zwischen Hüfte und Knöchel, Knie nach vorn (+x)."""
    dx, dy = ax - hx, ay - hy
    d = math.hypot(dx, dy)
    d = min(d, l1 + l2 - 1e-6)
    a = (l1 * l1 - l2 * l2 + d * d) / (2 * d)
    h = math.sqrt(max(0.0, l1 * l1 - a * a))
    ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)
    mx, my = hx + ux * a, hy + uy * a
    # Senkrechte, die nach vorn (+x) zeigt
    px, py = -uy, ux
    if px < 0:
        px, py = -px, -py
    return mx + px * h, my + py * h


class Seitengang:
    def __init__(self, konf_pfad):
        self.k = k = json.loads(Path(konf_pfad).read_text(encoding="utf-8"))
        basis = Path(konf_pfad).parent
        st = np.array(Image.open(basis / k["stand"]).convert("RGBA"))
        if "stand_ausschnitt" in k:
            x0, y0, x1, y1 = k["stand_ausschnitt"]
            st = st[y0:y1, x0:x1]
        self.st = st
        self.H, self.W = st.shape[:2]
        self.rumpf = self._rumpf()
        if "muster" in k["schuh"]:
            # Schuh als eigene Pixelzeichnung (Spitze rechts), Punkte in Musterkoordinaten
            mu = k["schuh"]["muster"]
            zeilen = mu["zeilen"]
            st_ = np.zeros((len(zeilen), max(len(z) for z in zeilen), 4), np.uint8)
            for y_, z in enumerate(zeilen):
                for x_, ch in enumerate(z):
                    if ch in mu["farben"]:
                        st_[y_, x_] = list(mu["farben"][ch]) + [255]
            k["schuh"]["feld"] = [0, st_.shape[0], 0, st_.shape[1]]
            sy0, sy1, sx0, sx1 = k["schuh"]["feld"]
            sch = st_
        else:
            sy0, sy1, sx0, sx1 = k["schuh"]["feld"]
            sch = st[sy0:sy1, sx0:sx1].copy()
        if "maske" in k["schuh"] and "muster" not in k["schuh"]:        # nur Pixel innerhalb des Polygons gehören zum Schuh (Hosensaum liegt darüber)
            from PIL import ImageDraw
            maske = Image.new("L", (self.W, self.H), 0)
            ImageDraw.Draw(maske).polygon([tuple(q) for q in k["schuh"]["maske"]], fill=1)
            sch[~np.array(maske, bool)[sy0:sy1, sx0:sx1]] = 0
        self.schuh = sch
        self.schuh_anker = (k["schuh"]["knoechel"][0] - sx0, k["schuh"]["knoechel"][1] - sy0)
        self.pal = {n: farbe(f) for n, f in k["farben"].items()}
        self.pal_fern = {n: farbe(f) for n, f in k["farben_fern"].items()}
        self.schuh_fern_map = {tuple(a): tuple(b) for a, b in k["schuh_fern"]}

    # ---------------------------------------------------------------- Rumpf
    def _rumpf(self):
        k = self.k
        r = self.st.copy()
        r[k["rumpf_bis"] + 1:] = 0
        for y_, x_ in k["rumpf_rechts_bis"]:          # [[y, letzte Spalte], …]: rechts davon ist Bein
            r[y_, x_ + 1:] = 0
        for y_, x_ in k.get("rumpf_links_ab", []):
            r[y_, :x_] = 0
        if "rumpf_dazu" in k:            # Polygon (z. B. Hand vor dem Bein): diese Stand-Pixel bleiben vorn
            from PIL import ImageDraw
            maske = Image.new("L", (self.W, self.H), 0)
            ImageDraw.Draw(maske).polygon([tuple(q) for q in k["rumpf_dazu"]], fill=1)
            mm = np.array(maske, bool) & (self.st[..., 3] > 0)
            r[mm] = self.st[mm]
        return r

    # ---------------------------------------------------------------- Bein
    def bein_bild(self, hx, hy, kx, ky, ax, ay, fern):
        """Zeichnet Ober- und Unterschenkel; Rückgabe RGBA-Ebene."""
        k = self.k
        P = self.pal_fern if fern else self.pal
        W, H = self.W, self.H
        yy, xx = np.mgrid[0:H, 0:W]
        cx, cy = xx + 0.5, yy + 0.5

        def seg(x0, y0, x1, y1):
            vx, vy = x1 - x0, y1 - y0
            L = math.hypot(vx, vy)
            ux, uy = vx / L, vy / L
            t = (cx - x0) * ux + (cy - y0) * uy
            # Querabstand: positiv = nach vorn (rechts von der Achse, wenn das Bein nach unten zeigt)
            s = -((cx - x0) * uy - (cy - y0) * ux)
            return t, s, L

        t1, s1, L1 = seg(hx, hy, kx, ky)
        t2, s2, L2 = seg(kx, ky, ax, ay)
        b_ob, b_un, b_um = k["breite_ober"], k["breite_unter"], k["breite_umschlag"]
        um_len = k["umschlag_laenge"]
        # Unterschenkel samt Umschlag
        b2 = np.where(t2 > L2 - um_len, b_um, b_un)
        in2 = (t2 >= 0) & (t2 <= L2 + 0.5) & (np.abs(s2 - k.get("versatz_unter", 0)) <= b2 / 2)
        # Oberschenkel verjüngt sich zum Knie hin auf die Breite des Unterschenkels
        b1 = b_ob + (b_un - b_ob) * np.clip(t1 / L1, 0, 1)
        in1 = (t1 >= -6) & (t1 <= L1) & (np.abs(s1) <= b1 / 2)
        knie = (cx - kx) ** 2 + (cy - ky) ** 2 <= (b_un / 2) ** 2
        m = in1 | in2 | knie
        # Teil je Pixel: Unterschenkel, wo t2 >= 0 (unterhalb des Knies), sonst Oberschenkel
        unten = (t2 >= -0.5) & m
        s = np.where(unten, s2, s1)
        b = np.where(unten, b2, b1)
        if k.get("rund"):
            # Weiche Hose (Opa, Sebastian 14.12.): Beinachse als Bogen durch Hüfte, Knie und Knöchel statt zweier
            # Strecken; Querabstand und Länge je Pixel zum nächsten Punkt des Bogens
            Cx, Cy = 2 * kx - (hx + ax) / 2, 2 * ky - (hy + ay) / 2
            tt = np.linspace(0, 1, 96)
            bx = (1 - tt) ** 2 * hx + 2 * (1 - tt) * tt * Cx + tt ** 2 * ax
            by = (1 - tt) ** 2 * hy + 2 * (1 - tt) * tt * Cy + tt ** 2 * ay
            tx, ty = np.gradient(bx), np.gradient(by)
            tl = np.hypot(tx, ty)
            tx, ty = tx / tl, ty / tl
            bogen = np.concatenate([[0], np.cumsum(np.hypot(np.diff(bx), np.diff(by)))])
            L = bogen[-1]
            dx_ = cx[..., None] - bx
            dy_ = cy[..., None] - by
            j = np.argmin(dx_ ** 2 + dy_ ** 2, axis=-1)
            ddx, ddy = np.take_along_axis(dx_, j[..., None], -1)[..., 0], np.take_along_axis(dy_, j[..., None], -1)[..., 0]
            vor = ddx * tx[j] + ddy * ty[j]
            s = -(ddx * ty[j] - ddy * tx[j])
            tlen = bogen[j] + vor
            L1 = L * k["ober"] / (k["ober"] + k["unter"])
            L2 = L - L1
            t2 = tlen - L1
            b1 = b_ob + (b_un - b_ob) * np.clip(tlen / L1, 0, 1)
            b2 = np.where(t2 > L2 - um_len, b_um, b_un)
            unten = t2 >= 0
            b = np.where(unten, b2, b1)
            # Saum wie im Stand: reicht "saum_tiefer" px über den Knöchel und weitet sich nach hinten glockig
            # um bis zu "saum_glocke" px (Mitte verschiebt sich, damit nur die Hinterkante wandert)
            tief = k.get("saum_tiefer", 0)
            frac = np.clip((t2 - (L2 - um_len)) / max(um_len + tief, 1), 0, 1) * unten
            gl = k.get("saum_glocke", 0) * frac ** 1.5
            b = b + gl
            s = s - gl / 2           # s positiv = hinten (links)
            m = (tlen >= -6) & (tlen <= L + 0.5 + tief * np.clip(0.5 + s / b, 0, 1)) & (np.abs(s) <= b / 2)   # hinten tiefer
            unten &= m
        img = np.zeros((H, W, 4), np.uint8)
        img[m] = P["hose"]
        hinten = -s + b / 2           # Abstand zur Hinterkante
        vorn = s + b / 2              # Abstand zur Vorderkante
        if "profil_hinten" in k:
            # Querprofil als Farbschlüssel je Pixelabstand von Hinter- bzw. Vorderkante (Index 0 = Umriss)
            for j, f in enumerate(k["profil_hinten"]):
                img[m & (hinten >= j) & (hinten < j + 1)] = P[f]
            for j, f in enumerate(k["profil_vorn"]):
                img[m & (vorn >= j) & (vorn < j + 1)] = P[f]
            if um_len:
                um = unten & (t2 > L2 - um_len)
                if k.get("umschlag_hinten"):
                    for j, f in enumerate(k["umschlag_hinten"]):
                        img[um & (hinten >= j) & (hinten < j + 1)] = P[f]
                if k.get("saum_falte"):
                    # gestrichelte Faltenlinie am oberen Saumrand (wie im alten Gang)
                    falte = um & (t2 <= L2 - um_len + 1) & (hinten >= 2) & (vorn >= 2) & ((xx // 2) % 3 != 2)
                    img[falte] = P["linie"]
        else:
            # Naht hinten (Linie im Abstand naht_hinten) und Schattenlinie vorn
            nh = k["naht_hinten"]
            naht = m & (hinten >= nh) & (hinten < nh + 1)
            if k.get("naht_luecken"):
                tt = np.where(unten, t2 + L1, t1)
                for a_, b_ in k["naht_luecken"]:
                    naht &= ~((tt >= a_) & (tt < b_))
            img[naht] = P["linie"]
            vs = k["schatten_vorn"]
            schat = m & (vorn >= vs) & (vorn < vs + 1)
            img[schat] = P["linie"]
            # Umschlag
            um = unten & (t2 > L2 - um_len)
            img[um] = P["umschlag"]
            oben_um = unten & (t2 > L2 - um_len) & (t2 <= L2 - um_len + 1)
            img[oben_um] = P["linie"]
            um_vs = um & (vorn >= vs) & (vorn < vs + 1)
            img[um_vs] = P["linie"]
        if "textur" in k:
            # Stoffmuster aus dem Stand (Schmidt, 20.12.): Innenpixel holen ihre Farbe aus einem geraden Stück Hose im
            # Stand, quer ab der Hinterkante, längs entlang der Beinachse; nur Farben aus "textur.farben"
            tx = k["textur"]
            x0, x1, y0, y1 = tx["x0"], tx["x1"], tx["y0"], tx["y1"]
            ph, pv = len(k.get("profil_hinten", [])), len(k.get("profil_vorn", []))
            tl = tlen if k.get("rund") else np.where(unten, t2 + L1, t1)
            innen = m & (hinten >= ph) & (vorn >= pv)
            qx = np.clip(np.floor(x0 + hinten - ph).astype(int), x0, x1)
            n = y1 - y0 + 1
            r_ = np.mod(np.floor(tl).astype(int), 2 * n)
            qy = y0 + np.where(r_ < n, r_, 2 * n - 1 - r_)          # gespiegelt weiter, keine Naht
            q = self.st[qy, qx]
            erlaubt = np.zeros(innen.shape, bool)
            for f in tx["farben"]:
                erlaubt |= (q[..., :3] == f).all(-1)
            ok = innen & erlaubt & (q[..., 3] > 0)
            neu = q.copy()
            if fern:
                neu[..., :3] = (neu[..., :3].astype(float) * tx.get("fern", 0.82)).astype(np.uint8)
            img[ok] = neu[ok]
        # Umriss: Maskenpixel mit Nachbar außerhalb (4er)
        aussen = ~m
        rand = m & (ndimage.binary_dilation(aussen, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)))
        img[rand] = P["umriss"]
        return img, m

    # ---------------------------------------------------------------- Schuh
    def _fuss_mit_zehen(self, grad, zehen_grad):
        """Barfuß (P21, 23.12.): Ferse und Spann drehen um den Ballen, die Zehen haben ihren eigenen Winkel und bleiben
        beim Abrollen flach. "schuh.ballen" = Drehpunkt, "schuh.zehen_ab" = erste Zehenspalte (Musterkoordinaten)."""
        bx, by = self.k["schuh"]["ballen"]
        ab = self.k["schuh"]["zehen_ab"]
        n = 2 * max(self.schuh.shape[:2]) + 8
        out = np.zeros((n, n, 4), np.uint8)
        m = n // 2
        for teil, g in (("zehen", zehen_grad), ("fuss", grad)):
            t = self.schuh.copy()
            if teil == "zehen":
                t[:, :ab - 1] = 0
            else:
                t[:, ab + 1:] = 0
            r, (rx, ry) = rotsprite(t, g, (bx, by))
            self.einsetzen(out, r, m - rx, m - ry)
        t = math.radians(grad)
        u, v = self.schuh_anker[0] - bx, self.schuh_anker[1] - by
        c, s_ = math.cos(t), math.sin(t)
        return out, (int(round(m + c * u + s_ * v)), int(round(m - s_ * u + c * v)))

    def schuh_bild(self, grad, fern, zehen_grad=None):
        if "ballen" in self.k["schuh"] and zehen_grad is not None:
            a, anker = self._fuss_mit_zehen(grad, zehen_grad)
        else:
            a, anker = rotsprite(self.schuh, grad, self.schuh_anker)
        if abs(grad) >= 0.5:
            # Einzelpixel entfernen und den Rand wieder in Umrissfarbe schließen
            m = a[..., 3] > 0
            nb = ndimage.convolve(m.astype(int), np.ones((3, 3), int), mode="constant") - m
            a[m & (nb <= 1)] = 0
            m = a[..., 3] > 0
            rand = m & ndimage.binary_dilation(~m, structure=np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool))
            dunkel = a[..., :3].astype(int).sum(-1) < 160
            um = np.array(self.k["farben"]["umriss"] + [255], np.uint8)
            a[rand & ~dunkel] = um
        if fern:
            a = a.copy()
            for src, dst in self.schuh_fern_map.items():
                mm = (a[..., :3] == np.array(src)).all(-1) & (a[..., 3] > 0)
                a[mm, :3] = dst
        return a, anker

    @staticmethod
    def einsetzen(ziel, quelle, ox, oy):
        h, w = quelle.shape[:2]
        H, W = ziel.shape[:2]
        x0, y0 = max(0, ox), max(0, oy)
        x1, y1 = min(W, ox + w), min(H, oy + h)
        if x1 <= x0 or y1 <= y0:
            return
        q = quelle[y0 - oy:y1 - oy, x0 - ox:x1 - ox]
        sel = q[..., 3] > 0
        ziel[y0:y1, x0:x1][sel] = q[sel]

    def fuss_lage(self, fuss, fern):
        """fuss: {"x": Bodenpunkt x relativ zur Hüfte, "art": ferse|flach|spitze|luft, "grad", "hoch"}.
        Liefert Schuhbild, Bildlage und Knöchelpunkt."""
        k = self.k
        boden = k["boden"]
        g = fuss.get("grad", 0)
        a, (axr, ayr) = self.schuh_bild(g, fern, fuss.get("zehen"))
        ys, xs = np.nonzero(a[..., 3] > 0)
        art = fuss["art"]
        hx = k["huefte"][0] + fuss.get("dx_huefte", 0)
        if art in ("flach", "luft"):
            # Knöchel x vorgegeben, Sohle (tiefstes Pixel) auf Boden minus Höhe
            kx = hx + fuss["x"]
            ox = int(round(kx)) - axr
            oy = boden - fuss.get("hoch", 0) - ys.max()
        elif art in ("ferse", "spitze"):
            # fester Punkt der Sohle (Ferse bzw. Spitze im flachen Schuh) bleibt beim Kippen am Boden liegen
            px_, py_ = k["schuh"][art]
            fx0, fy0 = k["schuh"]["feld"][2], k["schuh"]["feld"][0]
            u = px_ - fx0 - self.schuh_anker[0]
            v = py_ - fy0 - self.schuh_anker[1]
            t = math.radians(g)
            c, s_ = math.cos(t), math.sin(t)
            rx, ry = axr + c * u + s_ * v, ayr - s_ * u + c * v
            ziel_x = hx + fuss["x"]
            ziel_y = boden - (k["schuh"]["sohle"] - py_)
            ox = int(round(ziel_x - rx))
            oy = int(round(ziel_y - ry))
        elif art == "knoechel":
            # Knöchel direkt vorgegeben (Zwischenbilder im Schwung, aus Schlüsselstellungen interpoliert)
            ox = int(round(fuss["ax"])) - axr
            oy = int(round(fuss["ay"])) - ayr
        else:
            raise ValueError(art)
        return a, ox, oy, ox + axr, oy + ayr

    def bild(self, pose):
        k = self.k
        H, W = self.H, self.W
        out = np.zeros((H, W, 4), np.uint8)
        bob = pose.get("bob", 0)
        hx0, hy0 = k["huefte"]
        teile = []
        for seite in ("fern", "nah"):
            fern = seite == "fern"
            f = pose[seite]
            sch, ox, oy, kx_, ky_ = self.fuss_lage(f, fern)
            hx = hx0 + (k.get("huefte_fern_dx", 0) if fern else 0)
            hy = hy0 + bob
            knx, kny = ik(hx, hy, kx_ + 0.5, ky_ + k.get("knoechel_tief", 0) + 0.5, k["ober"], k["unter"])
            leg, m = self.bein_bild(hx, hy, knx, kny, kx_ + 0.5, ky_ + k.get("knoechel_tief", 0) + 0.5, fern)
            reach = math.hypot(kx_ - hx, ky_ - hy) / (k["ober"] + k["unter"])
            teile.append((seite, sch, ox, oy, leg, reach))
        for seite, sch, ox, oy, leg, reach in teile:
            # Schuh zuerst, Hosenbein (Umschlag) liegt darüber
            self.einsetzen(out, sch, ox, oy)
            sel = leg[..., 3] > 0
            out[sel] = leg[sel]
        r = np.roll(self.rumpf, bob, axis=0)
        if bob < 0:
            r[bob:] = 0
        sel = r[..., 3] > 0
        out[sel] = r[sel]
        if "arm" in k:
            self.arm_setzen(out, pose.get("arm", 0.0), bob)
        return out, [t[5] for t in teile]

    def arm_setzen(self, out, faktor, bob):
        """Hängender Arm (Polygon "arm.polygon" aus dem Stand) pendelt: Zeilen ab "arm.oben" werden nach unten
        zunehmend verschoben (Scherung, unterste Zeile um faktor × "arm.ausschlag" px), danach wird sein Rand zur
        Umgebung wieder mit der Umrissfarbe geschlossen."""
        from PIL import ImageDraw
        a = self.k["arm"]
        if "zeilen" in a:
            # genaue Maske je Zeile: {"y": [x0, x1]} (beide einschließlich), Pixel für Pixel aus dem Stand freigestellt
            mm = np.zeros((self.H, self.W), bool)
            for y, (x0, x1) in a["zeilen"].items():
                mm[int(y), x0:x1 + 1] = True
        else:
            maske = Image.new("L", (self.W, self.H), 0)
            ImageDraw.Draw(maske).polygon([tuple(q) for q in a["polygon"]], fill=1)
            mm = np.array(maske, bool)
        mm &= self.st[..., 3] > 0
        ys = np.nonzero(mm.any(1))[0]
        y0, y1 = a["oben"], ys.max()
        teil = np.zeros_like(self.st)
        tm = np.zeros(mm.shape, bool)
        for y in ys:
            if a.get("starr"):
                # Hand als festes Stück (Opa, Sebastian 14.12.: gescherte Hand wirkte gummiartig): Finger ab Zeile
                # "starr_ab" verschieben sich ganz, an den Umkehrpunkten des Pendels etwas höher (Kreisbogen um die
                # Schulter); der Handrücken darüber bleibt oben am Jackensaum und folgt nach unten der Hand (Handgelenk)
                sa = a.get("starr_ab", y0)
                anteil = 1.0 if y >= sa else max(0.0, (y - y0) / max(sa - y0, 1))
                dx = int(round(faktor * a["ausschlag"] * anteil))
                dy = -int(round(abs(faktor) * a.get("heben", 0))) if y >= sa else 0
            else:
                dx = int(round(faktor * a["ausschlag"] * max(0.0, (y - y0) / (y1 - y0))))
                dy = 0
            xs = np.nonzero(mm[y])[0]
            yy = y + bob + dy
            if not (0 <= yy < self.H) or yy < y0 + bob:     # kommt unter dem Jackensaum hervor
                continue
            teil[yy, xs + dx] = self.st[y, xs]
            tm[yy, xs + dx] = True
        um = np.array(self.k["farben"]["umriss"] + [255], np.uint8)
        kreuz = np.array([[0, 1, 0], [1, 1, 1], [0, 1, 0]], bool)
        # Rand nur dort schließen, wo neben der Hand nichts liegt (über der Hose bleibt sie wie im Stand offen)
        leer = (out[..., 3] == 0) & ~tm
        rand = tm & ndimage.binary_dilation(leer, structure=kreuz)
        rand[: a.get("rand_ab", 0) + bob] = False
        hell = teil[..., :3].astype(int).sum(-1) > 300
        teil[rand & hell] = um
        out[tm] = teil[tm]


def posen_aus_bahn(sg):
    """Fußbahn als Funktion der Phase p in [0, 8) (8 = ein Doppelschritt), "bilder" gleichmäßig verteilt.
    Stand (p 0..4): Ferse setzt auf und senkt die Spitze (0..1), flach (1..3), Abrollen über die Spitze (3..4);
    der Bodenpunkt wandert dabei gleichmäßig um S/2 je Phaseneinheit nach hinten, die Füße rutschen nicht.
    Schwung (p 4..8): Knöchel und Neigung durch die Schlüsselstellungen "schwung" (Catmull-Rom)."""
    k = sg.k
    b = k["bahn"]
    S = b["schritt"]
    v = S / 2.0
    hx, boden = k["huefte"][0], k["boden"]

    def stand(p):
        kn = k["schuh"]["knoechel"][0]
        if p < 1:
            return {"art": "ferse", "x": S - p * v + k["schuh"]["ferse"][0] - kn, "grad": b["ferse_grad"] * (1 - p)}
        if p <= 3:
            return {"art": "flach", "x": S - p * v}
        f = {"art": "spitze", "x": S - p * v + k["schuh"]["spitze"][0] - kn, "grad": b["spitze_grad"] * (p - 3)}
        if "ballen" in k["schuh"]:
            f["zehen"] = 0
        return f

    def knoechel(f):
        _, _, _, ax, ay = sg.fuss_lage(f, False)
        return ax - hx, ay, f.get("grad", 0)

    keys = [knoechel(stand(4.0))] + [knoechel(dict(f, art="luft")) for f in b["schwung"]] + [knoechel(stand(0.0))]
    # Phasen der Schlüssel: 4, 5, 6, 7, 8
    def schwung(p):
        t = p - 4.0
        i = min(int(math.floor(t)), 3)
        u = t - i
        P = [keys[max(0, i - 1)], keys[i], keys[i + 1], keys[min(4, i + 2)]]
        out = []
        for j in range(3):
            p0, p1, p2, p3 = (q[j] for q in P)
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * u + (2 * p0 - 5 * p1 + 4 * p2 - p3) * u * u
                              + (-p0 + 3 * p1 - 3 * p2 + p3) * u ** 3))
        f = {"art": "knoechel", "ax": hx + out[0], "ay": out[1], "grad": out[2]}
        if "ballen" in k["schuh"]:                       # Zehen folgen dem Fuß nach dem Abheben erst nach und nach
            f["zehen"] = out[2] * min(1.0, 0.35 + t / 3)
        return f

    def fuss(p):
        p = p % 8.0
        return stand(p) if p <= 4.0 else schwung(p)

    bob_k = b["bob"]          # Hüfthöhe an p = 0, 1, 2, 3 (wiederholt sich je Schritt); acht Werte = Hinken
    nb = len(bob_k)

    def bob(p):
        q = p % float(nb)
        i = int(math.floor(q)); u = q - i
        return int(round(bob_k[i] * (1 - u) + bob_k[(i + 1) % nb] * u))

    n = b["bilder"]
    arm_phase = b.get("arm_phase", 4.0)       # Arm vorn, wenn das nahe Bein hinten ist (Gegenschwung)
    def arm(p):
        return math.cos(2 * math.pi * (p - arm_phase) / 8.0)

    return [{"bob": bob(8.0 * i / n), "nah": fuss(8.0 * i / n), "fern": fuss(8.0 * i / n + 4.0), "arm": arm(8.0 * i / n)}
            for i in range(n)]


def main():
    konf, ziel = sys.argv[1], Path(sys.argv[2])
    ziel.mkdir(parents=True, exist_ok=True)
    sg = Seitengang(konf)
    bilder = []
    posen = posen_aus_bahn(sg) if "bahn" in sg.k else sg.k["posen"]
    for i, pose in enumerate(posen):
        b, reach = sg.bild(pose)
        bilder.append(b)
        print(i, "Reichweite fern %.2f nah %.2f" % tuple(reach))
    streifen = np.concatenate(bilder, axis=1)
    Image.fromarray(streifen).save(ziel / "seitengang.png")
    return bilder


if __name__ == "__main__":
    main()
