"""Treppen-Gang für Max aus dem Lauf-Rig: Füße per IK auf echte Stufen gesetzt (Sebastian 9.12.).

Vorher: treppe_walk hob den Fuß nur 14 px (im Spiel), die Stufen im Treppenhaus sind 18 bis 29 px hoch; beide Füße
standen beim Aufsetzen auf einer Höhe, deshalb sank immer ein Fuß in die Stufe oder hing in der Luft.

Hier wird die Bewegung aus der Stufengeometrie gerechnet (Sheet-Pixel, Maßstab im Treppenhaus 0,85):
- Stufe T = 34 px breit, R = 25 px hoch (Mittel der Stufen im Treppenhaus: 29 und 21 px im Spiel);
- ein Schritt je Stufe, 8 Bilder je Schritt, 16 je Zyklus; Bild 0 setzt das nahe Bein auf, Bild 8 das ferne;
- der Standfuß steht flach, die Hüfte bleibt im Bild fest; der Standfuß wandert je Schritt T nach hinten und
  R nach unten (aufwärts) bzw. oben (abwärts), so steigt der Körper gleichmäßig;
- der Schwungfuß folgt Stützpunkten, die die Stufenkanten mit Schuhspitze und Ferse frei lassen (geprüft);
- Knie und Unterschenkel per Zwei-Gelenk-IK (Oberschenkel 28, Unterschenkel 22 px), Knie nach vorn.
„ab“ ist der eigene Abwärts-Gang (vorwärts hinunter, im Spiel gespiegelt nach links), nicht der Aufwärts-Gang
rückwärts.

Ausgabe: tools/lauf_rig/clips/treppe_<auf|ab>.json (Winkel), figuren/max/treppe_<auf|ab>.json (Konfiguration),
figuren/max/treppe_<auf|ab>.png (Streifen über bein_rig.py) und _plan.json (Knöchel je Bild).
Nach dem Einbau (tools/animation_einbau.py max) schreibt `--tabelle` game/daten/figuren_treppe.json: je Bild der
Standfuß (Knöchel und Sohle relativ zum Figurenursprung), damit CQRaum den Körper genau auf die Stufe setzt.

Aufruf:  python3 tools/lauf_rig/treppe_rig.py            (Streifen bauen und prüfen)
         python3 tools/animation_einbau.py max
         python3 tools/lauf_rig/treppe_rig.py --tabelle   (nach dem Einbau)
"""
import json
import math
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image

WURZEL = Path(__file__).resolve().parents[2]
LR = WURZEL / "tools" / "lauf_rig"
FIG = LR / "figuren" / "max"
SPIEL = WURZEL / "game"

T, R = 34.0, 25.0          # Stufe im Sheet (Spiel / 0,85)
L1, L2 = 28.0, 22.0        # Ober-, Unterschenkel (konfig.json)
SOHLE = 15.0               # Knöchel über der Sohle (Stand: Gelenk 171, Boden 186)
FERSE, SPITZE = 9.0, 23.0  # Schuh hinter / vor dem Knöchel
KNOECHEL_IN = 10.0         # Knöchel so weit hinter der Stufenvorderkante (Schuh 32 px auf 34 px Stufe)
N = 8                      # Bilder je Schritt
# Im Spiel sind die Stufen 26 bis 34 px breit (Schuh 27 px): aufwärts setzt der Knöchel 7 Sheet-px hinter der Kante
# auf (Ferse steht 2 px über, die Spitze stößt auch auf schmalen Stufen nicht an die nächste Setzstufe); abwärts
# 10 px, dort steht die Spitze über die Kante der unteren Stufe.
KNOECHEL_IN_SPIEL = {"auf": 7.0, "ab": 10.0}

# Lage des Knöchels zur Hüfte beim Aufsetzen (x vor, y unter der Hüfte) und Stützpunkte des Schwungfußes
# (s, Knöchel x, Sohle über der Starttreppe) in Weltkoordinaten der Treppe; Start (KNOECHEL_IN, 0), Ziel zwei
# Stufen weiter.
VARIANTEN = {
    # Sebastian 9.12. nachmittags: „als ob er in die Hocke geht“. Deshalb steht die Hüfte höher: Beim Aufwärtsgehen
    # hebt der hintere Fuß vor dem Abdruck die Ferse (dreht auf der Spitze, "ferse"), abwärts setzt der vordere Fuß
    # mit der Spitze zuerst auf und rollt ab ("spitze"). Beides verlängert das Bein um bis zu 15 px.
    # "landung": Knöchel des flach gedachten vorderen Fußes beim Aufsetzen relativ zur Hüfte.
    # 10.12.2026 (Animationsprüfung): mit der Sohle in der Rechnung reichte das Bein abwärts beim Aufsetzen nicht
    # bis zur Stufe (Hüfte 56 px darüber, Bein höchstens 50), aufwärts beim Abdruck knapp nicht; der Fuß hing in
    # der Luft. Hüfte abwärts 6,5 px, aufwärts 1 px tiefer, so erreicht das Standbein in jedem Bild die Stufe.
    # aufwärts: Ferse hoch, dann Knie hoch nach vorn, Fuß über die Kante
    "auf": {"stufe": +1, "landung": (16.0, 35.0), "ferse": (0.55, -0.75),
            "bahn": [(0.0, 16.2, 15.7, -0.75), (0.12, 17, 21, -0.8), (0.25, 17.5, 30, -0.8), (0.4, 22, 40, -0.6),
                     (0.55, 40, 47, -0.3), (0.7, 54, 54, -0.12), (1.0, 78, 50, 0.0)]},
    # abwärts: Ferse heben, Fuß gleich nach vorn über die Kante (10.12.: Fuß beim Abheben nur halb so weit gekippt,
    # mit der Sohle in der Rechnung stieß sonst die Ferse in die obere Stufe), solange die Hüfte noch hoch ist (g: Körper senkt
    # sich erst, wenn der Schwungfuß über der Kante ist), dann hinunter und mit der Spitze zuerst aufsetzen
    "ab": {"stufe": -1, "landung": (18.0, 49.5), "senken": "spaet", "spitze": (None, -0.6),
           "bahn": [(0.0, 10, 0, 0.0), (0.12, 12, 9, -0.2), (0.3, 34, 5, -0.2), (0.5, 52, -4, -0.3),
                    (0.75, 70, -20, -0.45), (0.9, 79, -30, -0.55), (1.0, 82.1, -37.0, -0.6)]},
}


def pchip(pkte, s):
    from scipy.interpolate import PchipInterpolator
    ss = [p[0] for p in pkte]
    return tuple(float(PchipInterpolator(ss, [p[j] for p in pkte])(s)) for j in (1, 2, 3))


def g(v, phase):
    """Anteil des Höhenwechsels nach dem Bruchteil phase eines Schritts (aufwärts gleichmäßig)."""
    if v.get("senken") == "weich":
        return phase * phase * (3 - 2 * phase)
    if v.get("senken") == "spaet":     # erst 30 % des Schritts gestreckt bleiben, dann absinken
        return glatt((phase - 0.3) / 0.7)
    return phase


def glatt(u):
    u = max(0.0, min(1.0, u))
    return u * u * (3 - 2 * u)


def fusswinkel_stand(v, phase):
    """Fußwinkel in der Standphase: aufwärts am Ende Ferse hoch, abwärts am Anfang Spitze zuerst."""
    if "ferse" in v:
        ab, f = v["ferse"]
        return f * glatt((phase - ab) / (1.0 - ab))
    if "spitze" in v:
        bis, f = v["spitze"]
        if bis is None:                 # Ferse senkt sich mit dem Körper
            return f * (1.0 - g(v, phase))
        return f * (1.0 - glatt(phase / bis))
    return 0.0


def spitze_vektor(f):
    """Vom Knöchel zur Schuhspitze an der Sohle (x vor, y nach unten), Fuß um f gedreht (f < 0: Ferse hoch).

    Animationsprüfung 10.12.2026: Vorher lag die Spitze in der Rechnung auf Knöchelhöhe. bein_rig.py dreht den Schuh
    aber um den Knöchel, und die Sohle liegt SOHLE tiefer; mit gehobener Ferse stand die sichtbare Spitze darum bis
    zu 8 px über der Stufe (im Spiel: Max schwebte kurz vor jedem Schritt).
    """
    a = -f
    return SPITZE * math.cos(a) - SOHLE * math.sin(a), SPITZE * math.sin(a) + SOHLE * math.cos(a)


def sohlenpunkt(px, f):
    """Punkt der Sohle px vor dem Knöchel (Ferse: -FERSE), Fuß um f gedreht: Versatz x vor, y nach unten."""
    a = -f
    return px * math.cos(a) - SOHLE * math.sin(a), px * math.sin(a) + SOHLE * math.cos(a)


def flach(dx, dy, f):
    """Knöchel des flach gedachten Fußes (Spitze an der Sohle bleibt, wo sie ist): für Prüfung und Tabelle."""
    sx, sy = spitze_vektor(f)
    return dx + sx - SPITZE, dy + sy - SOHLE


def plan(var):
    """Knöchel je Bild (i = 0..2N-1) für beide Beine relativ zur Hüfte, Fußwinkel, Standbein."""
    v = VARIANTEN[var]
    rs = v["stufe"] * R
    lx, ly = v["landung"]
    ende_y = ly + rs                     # Hüfte über dem Knöchel am Ende der Standphase

    def bein(phase):
        if phase < 1.0:                  # Standphase: Fuß wandert nach hinten, dreht ggf. auf der Spitze (Sohle)
            f = fusswinkel_stand(v, phase)
            sx, sy = spitze_vektor(f)
            return (lx - T * phase + SPITZE - sx, ly + rs * g(v, phase) + SOHLE - sy, f, True)
        s = phase - 1.0
        x, h, f = pchip(v["bahn"], s)
        hx = KNOECHEL_IN - (lx - T) + T * s   # Hüfte (Welt-x), Start-Knöchel bei KNOECHEL_IN
        hh = ende_y + rs * g(v, s)      # Hüfte über dem Start-Knöchel
        dx = x - hx
        dy = hh - h                     # Knöchel liegt h über dem Start-Knöchel
        return (dx, dy, f, False)

    out = []
    for i in range(2 * N):
        t = i / N
        out.append({"nah": bein(t % 2.0), "fern": bein((t + 1.0) % 2.0)})
    return out


def ik(dx, dy):
    d = max(abs(L1 - L2) + 0.5, min(L1 + L2 - 0.01, math.hypot(dx, dy)))
    phi = math.atan2(dx, dy)
    alpha = math.acos(max(-1.0, min(1.0, (L1 * L1 + d * d - L2 * L2) / (2 * L1 * d))))
    o = phi + alpha
    kx, ky = L1 * math.sin(o), L1 * math.cos(o)
    u = math.atan2(dx - kx, dy - ky)
    return o, u


def pruefen(var, p):
    """Füße gegen die Stufen: Standfuß flach auf der Stufe, Schwungfuß (Spitze, Ferse, Sohle) über den Kanten."""
    v = VARIANTEN[var]
    rs = v["stufe"] * R
    lx, ly = v["landung"]
    fehler = []
    for i, e in enumerate(p):
        t = i / N
        # Hüfte in Welt: x = KNOECHEL_IN + T - lx + T*t, Höhe über Stufe 0 = (Knöchel der Landung) ...
        hx = KNOECHEL_IN + T - lx + T * t
        hh = SOHLE + rs + ly + rs * (math.floor(t) + g(v, t % 1.0))   # Hüfte über Stufe 0 (Stufe 1 bei rs)
        for s_ in ("nah", "fern"):
            dx, dy, f, steht = e[s_]
            ax, ah = hx + dx, hh - dy - SOHLE   # Knöchel x, Sohle über Stufe 0 (flacher Fuß)
            punkte = []
            for p_ in (-FERSE, 0.0, SPITZE):
                ox, oy = sohlenpunkt(p_, f)
                punkte.append((hx + dx + ox, hh - dy - oy))
            for px, py in punkte:
                k = math.floor(px / T)
                stufe = k * rs
                if py < stufe - 0.6:
                    fehler.append(f"{var} Bild {i} {s_}: x {px:.0f} Sohle {py:.1f} unter Stufe {stufe:.0f}")
            if steht:
                fdx, fdy = flach(dx, dy, f)
                ax, ah = hx + fdx, hh - fdy - SOHLE
                k = math.floor(ax / T)
                if abs(ah - k * rs) > 0.6 and abs(ah - (k + 1) * rs) > 0.6:
                    fehler.append(f"{var} Bild {i} {s_}: Standfuß {ah - k * rs:+.1f} neben der Stufe")
    return fehler


# Oberkörper (Sebastian 9.12.: „besser, aber noch nicht gut“, steif): beim Steigen lehnt man sich vor, und der
# Körper wippt mit dem Schritt. Der Rumpf über der Hüfte wird geschert (Kopf VORLAGE px nach vorn, an der Hüfte 0)
# und in den Bildern mit gestrecktem Standbein WIPPEN px angehoben. Die Beine bleiben, wo sie sind.
VORLAGE = {"auf": 4, "ab": 1}
WIPPEN = 1


def oberkoerper(var, p, k):
    pfad = FIG / f"treppe_{var}.png"
    a = np.array(Image.open(pfad).convert("RGBA"))
    n = len(p); bw = a.shape[1] // n
    rand = k.get("rand", 16)
    hy = k["huefte"][1] + rand
    for i in range(n):
        b = a[:, i * bw:(i + 1) * bw].copy()
        ys = np.nonzero(b[..., 3].any(1))[0]
        oben = int(ys.min())
        steht = "nah" if p[i]["nah"][3] else "fern"
        dx, dy, f, _ = p[i][steht]
        gestreckt = math.hypot(dx, dy) >= L1 + L2 - 4
        hub = WIPPEN if gestreckt else 0
        neu = b.copy()
        neu[:hy + 1] = 0
        for y in range(oben, hy + 1):
            versatz = int(round(VORLAGE[var] * (hy - y) / max(1, hy - oben)))
            zeile = b[y]
            ziel_y = y - hub
            if versatz:
                zeile = np.roll(zeile, versatz, axis=0)
            m = zeile[..., 3] > 0
            neu[ziel_y][m] = zeile[m]
        if hub:  # Lücke unter dem gehobenen Rumpf mit der Zeile darunter schließen
            m = (neu[hy, :, 3] == 0) & (b[hy, :, 3] > 0)
            neu[hy][m] = b[hy][m]
        a[:, i * bw:(i + 1) * bw] = neu
    Image.fromarray(a).save(pfad)


def bauen(var):
    p = plan(var)
    eintraege = []
    for e in p + [p[0]]:
        w = {}
        for s_ in ("nah", "fern"):
            dx, dy, f, _ = e[s_]
            if s_ == "fern":
                dx += 3.0                         # fernes Hüftgelenk sitzt 3 px weiter hinten (huefte_fern_dx)
            o, u = ik(dx, dy)
            w[s_] = [o, u, f]
        w["nah_arm"] = [0.0, 0.0]; w["fern_arm"] = [0.0, 0.0]; w["rumpf"] = 0.0; w["hoehe"] = 1.0
        eintraege.append(w)
    clip = LR / "clips" / f"treppe_{var}.json"
    clip.write_text(json.dumps(eintraege, indent=0), encoding="utf-8")
    k = json.loads((FIG / "konfig.json").read_text(encoding="utf-8"))
    k.update({"winkel": f"../../clips/treppe_{var}.json", "zyklus": [0, 2 * N], "bilder": 2 * N, "ms": 95,
              "fuss_faktor": 1.0, "bob": "huefte"})
    (FIG / f"treppe_{var}.json").write_text(json.dumps(k, indent=1), encoding="utf-8")
    subprocess.run([sys.executable, str(LR / "bein_rig.py"), str(FIG / f"treppe_{var}.json"), f"treppe_{var}"],
                   check=True)
    oberkoerper(var, p, k)
    (FIG / f"treppe_{var}_plan.json").write_text(json.dumps(
        [{s_: [round(x, 2) if isinstance(x, float) else x for x in e[s_]] for s_ in ("nah", "fern")} for e in p],
        indent=0), encoding="utf-8")
    return pruefen(var, p)


SOHLE_SICHT = __import__("os").environ.get("TREPPE_SOHLE") == "sicht"


def schuh_unten(f):
    """Tiefster Pixel des Schuhs unter dem Knöchel, wenn bein_rig.py ihn um f dreht (+1 für den Umriss)."""
    k = json.loads((FIG / "konfig.json").read_text(encoding="utf-8"))
    sc = k["schuh"]
    st = np.asarray(Image.open(FIG / k["stand"]).convert("RGBA"))
    roh = st[sc["zeilen"][0]:sc["zeilen"][1], sc["spalten"][0]:sc["spalten"][1]].copy()
    gx, gy = sc["gelenk"][0] - sc["spalten"][0], sc["gelenk"][1] - sc["zeilen"][0]
    h, w = roh.shape[:2]
    gr = int(math.hypot(h, w)) * 2 + 4
    gross = np.zeros((gr, gr, 4), np.uint8)
    gross[gr // 2 - gy:gr // 2 - gy + h, gr // 2 - gx:gr // 2 - gx + w] = roh
    img = np.asarray(Image.fromarray(gross).rotate(math.degrees(f), resample=Image.NEAREST,
                                                    center=(gr // 2, gr // 2)))
    return float(np.nonzero(img[..., 3].any(1))[0].max() - gr // 2 + 1)


def tabelle():
    """Nach dem Einbau: Standfuß je Bild in Figurenkoordinaten (Ursprung unten Mitte der Zelle, Sheet-px)."""
    d = json.loads((SPIEL / "daten" / "figuren" / "max.json").read_text(encoding="utf-8"))
    cw, ch = d["bild"]; sp = int(d.get("spalten", 10 ** 6))
    blatt = np.asarray(Image.open(SPIEL / "grafik" / "figuren" / "max.png").convert("RGBA"))
    k = json.loads((FIG / "konfig.json").read_text(encoding="utf-8"))
    rand = k.get("rand", 16)
    hx0, hy0 = k["huefte"][0] + rand, k["huefte"][1] + rand
    aus = {}
    for var, anim in (("auf", "treppe_walk"), ("ab", "treppe_ab_walk")):
        a = d["animationen"][anim]
        streifen = np.asarray(Image.open(FIG / f"treppe_{var}.png").convert("RGBA"))
        p = json.loads((FIG / f"treppe_{var}_plan.json").read_text(encoding="utf-8"))
        n = len(p); bw = streifen.shape[1] // n
        bilder, sicht = [], []
        for i in range(n):
            nr = a["von"] + (a.get("folge") or list(range(a["bilder"])))[i]
            r_, c_ = divmod(nr, sp)
            zelle = blatt[r_ * ch:(r_ + 1) * ch, c_ * cw:(c_ + 1) * cw]
            rig = streifen[:, i * bw:(i + 1) * bw]
            zy, zx = np.nonzero(zelle[..., 3] > 0); ry, rx = np.nonzero(rig[..., 3] > 0)
            ox, oy = zx.min() - rx.min(), zy.min() - ry.min()
            assert (zelle[ry + oy, rx + ox, 3] > 0).all(), f"{anim} Bild {i}: Streifen liegt nicht deckungsgleich"
            steht = "nah" if p[i]["nah"][3] else "fern"
            # Knöchel dort, wo das Rig ihn wirklich zeichnet: Ist das Bein zu kurz für den Plan (abwärts kurz nach
            # dem Aufsetzen, aufwärts beim Abdruck), streckt die IK es nur bis L1 + L2; der Fuß hängt dann über der
            # Stufe. Vorwärts gerechnet aus den Winkeln (Animationsprüfung 10.12.2026), sonst schwebte Max dort.
            pdx, pdy, pf = p[i][steht][:3]
            versatz = 3.0 if steht == "fern" else 0.0     # fernes Hüftgelenk (wie in bauen)
            o, u = ik(pdx + versatz, pdy)
            rdx = L1 * math.sin(o) + L2 * math.sin(u) - versatz
            rdy = L1 * math.cos(o) + L2 * math.cos(u)
            dx, dy = flach(rdx, rdy, pf)
            # Sohle unter der Hüfte: geplant (Spitze dreht auf der Stufe; gleichmäßiger Körperweg) oder der tiefste
            # gezeichnete Schuhpunkt (TREPPE_SOHLE=sicht, nur zum Vergleich)
            sohle = rdy + schuh_unten(pf) if SOHLE_SICHT else dy + SOHLE
            ax = hx0 + dx + ox - cw / 2.0
            ay = hy0 + dy + oy - ch
            # [Knöchel x, Sohle y] des Standfußes und welches Bein. Sohle = tiefster Punkt des gezeichneten Schuhs
            # (10.12.2026; vorher Knöchel + SOHLE des flach gedachten Fußes, mit gehobener Ferse lag die Spitze höher)
            bilder.append([round(ax, 1), round(hy0 + sohle + oy - ch, 1), steht])
            # sichtbare Schuhunterkante im Spitzenbereich dieses Bilds (für den Versatz unten)
            sx = int(round(ax + cw / 2.0))
            spitze = np.nonzero((zelle[:, sx + 8:sx + 26, 3] > 0).any(1))[0]
            sicht.append(bilder[-1][1] - (float(spitze.max()) + 1.0 - ch))
        # bein_rig.py (bob "huefte") schiebt den ganzen Streifen um einen festen Betrag nach unten, damit der
        # tiefste Fuß den Boden berührt; die Hüfte liegt dann nicht mehr bei hy0. Der Betrag ist für alle Bilder
        # gleich: aus dem Median der Abweichung zur sichtbaren Schuhkante (ganze Pixel). Vorher fehlte er, Max
        # schwebte auf der Treppe 3 bis 5 Sheet-px über den Stufen (Animationsprüfung 10.12.2026).
        versatz_y = round(float(np.median(sicht)))
        for b_ in bilder:
            b_[1] = round(b_[1] - versatz_y, 1)
        aus[anim] = {"landung": [0, N], "knoechel_in": KNOECHEL_IN_SPIEL[var], "stufe": [T, R], "bilder": bilder}
    ziel = SPIEL / "daten" / "figuren_treppe.json"
    ziel.write_text(json.dumps({"max": aus}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("geschrieben", ziel.relative_to(WURZEL))


if __name__ == "__main__":
    if "--tabelle" in sys.argv:
        tabelle()
    else:
        alle = []
        for var in VARIANTEN:
            alle += bauen(var)
        print("\n".join(alle) or "Füße frei von den Stufenkanten, Standfuß auf der Stufe")
