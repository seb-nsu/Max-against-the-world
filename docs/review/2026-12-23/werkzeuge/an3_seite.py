#!/usr/bin/env python3
"""Prüfer an3 (Review 23.12.2026, nur lesen): Figurenseiten für die Bestandsprüfung.

  python3 an3_seite.py ORDNER BLATT ZIEL_PREFIX [ANIM ...]

ORDNER ist /home/user/pr-pruef/main-finale oder main-welt-4. Je Animation eine Zeile:
die verschiedenen Zellen der Folge aus origin/main (2-fach auf Grün; bei idle/talk/ruhe_gemalt nur
Zelle 0 ganz und von den anderen die Stelle, die sich ändert, 3-fach), daneben Bilder der Raumaufnahme
aus dem fertigen Prüfblatt (erste, mittlere, letzte) und je Standort einmal „Raum ganz“.
Seiten höchstens rund 1900×1900 px: ZIEL_PREFIX_1.png, _2.png …
"""
import os
import sys

from PIL import Image, ImageChops, ImageDraw

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HIER)
import anim_vergleich as av  # noqa: E402

GRUEN = (52, 104, 64, 255)
BREIT = 1900


def auf_gruen(im, skala):
    k = Image.new("RGBA", im.size, GRUEN)
    k.alpha_composite(im)
    return k.resize((im.width * skala, im.height * skala), Image.NEAREST) if skala != 1 else k


def zeilen_bild(kacheln, breit=BREIT):
    """Kacheln (Bild, Text) nebeneinander, mit Umbruch."""
    reihen, akt, x = [], [], 0
    for im, t in kacheln:
        if akt and x + im.width + 4 > breit:
            reihen.append(akt); akt, x = [], 0
        akt.append((im, t)); x += im.width + 4
    if akt:
        reihen.append(akt)
    h = sum(max(i.height for i, _ in r) + 14 for r in reihen)
    aus = Image.new("RGBA", (breit, h), (20, 20, 20, 255))
    d = ImageDraw.Draw(aus)
    y = 0
    for r in reihen:
        x = 0
        for im, t in r:
            d.text((x + 2, y), t, fill=(200, 200, 200, 255))
            aus.paste(im, (x, y + 12)); x += im.width + 4
        y += max(i.height for i, _ in r) + 14
    return aus


def raum_aus_blatt(pfad, zell_h_blatt):
    """Raumzeile und Raum ganz aus dem fertigen Prüfblatt schneiden."""
    if not os.path.exists(pfad):
        return [], None
    b = Image.open(pfad).convert("RGBA")
    y_ganz = b.height - 366
    y_raum = 16 + zell_h_blatt + 6
    ganz = b.crop((66, y_ganz, 66 + 640, y_ganz + 360))
    h = y_ganz - 6 - y_raum
    if h < 20:
        return [], ganz
    streifen = b.crop((66, y_raum, b.width, y_raum + h))
    # Bilder sind durch 2 px dunkle Spalten getrennt: Breite aus erster Trennspalte bestimmen
    px = streifen.load()
    w1 = None
    for x in range(10, streifen.width - 2):
        if all(px[x, yy][:3] == (20, 20, 20) and px[x + 1, yy][:3] == (20, 20, 20) for yy in range(0, h, 7)):
            w1 = x; break
    if not w1:
        return [streifen], ganz
    n = 0
    while (n + 1) * (w1 + 2) <= streifen.width and px[min(streifen.width - 1, n * (w1 + 2) + w1 // 2), h // 2][:3] != (20, 20, 20):
        n += 1
    teile = [streifen.crop((i * (w1 + 2), 0, i * (w1 + 2) + w1, h)) for i in range(n)]
    return teile, ganz


def main():
    ordner, blatt, ziel = sys.argv[1:4]
    nur = sys.argv[4:]
    d = av.daten(av.MAIN, blatt)
    sheet = av.blatt(av.MAIN, blatt)
    w, h = d["bild"]
    sp = d.get("spalten") or max(1, sheet.width // w)
    dateien = sorted(f for f in os.listdir(ordner) if f.startswith(blatt + "__") and f.endswith(".png"))
    anims = [f[len(blatt) + 2:-4] for f in dateien]
    vorn = [a for a in ("idle", "ruhe_gemalt", "talk", "talk_alt", "reden_pose", "walk") if a in anims]
    anims = vorn + [a for a in anims if a not in vorn]
    if nur:
        anims = [a for a in anims if a in nur]
    bloecke, ganz_gesehen = [], {}
    for anim in anims:
        a = d["animationen"][anim]
        folge = a.get("folge") or list(range(a["bilder"]))
        einzel = []
        for i in folge:
            if i not in einzel:
                einzel.append(i)
        zellen = {}
        for i in einzel:
            n = a["von"] + i
            x, y = (n % sp) * w, (n // sp) * h
            zellen[i] = sheet.crop((x, y, x + w, y + h))
        # gemeinsamer Zuschnitt
        kk = [z.getbbox() for z in zellen.values() if z.getbbox()]
        k = (max(0, min(q[0] for q in kk) - 3), max(0, min(q[1] for q in kk) - 3),
             min(w, max(q[2] for q in kk) + 3), min(h, max(q[3] for q in kk) + 3))
        zs = {i: z.crop(k) for i, z in zellen.items()}
        # Höhe der Blattzeile wie im Prüfblatt (für den Raumzuschnitt)
        bl, _, _ = av.bilder(av.MAIN, blatt, anim)
        import pr_pruefblatt as pp
        z1 = pp.zuschnitt(pp.auswahl(bl, 16))
        hoechst = max(im.height for im in z1)
        sk_blatt = 2 if hoechst <= 130 and sum(im.width for im in z1) * 2 < 2400 else 1
        zell_h_blatt = hoechst * sk_blatt
        kacheln = []
        sparsam = anim in ("idle", "talk", "ruhe_gemalt")
        zw, zh = k[2] - k[0], k[3] - k[1]
        gross = 2 if zh * 2 <= 480 else 1
        if len(einzel) > 10:
            gross = 1 if zh > 130 else 2
        if anim == "ruhe_gemalt":
            gross = 1
        erst = einzel[0]
        for i in einzel:
            if sparsam and i != erst:
                diff = ImageChops.difference(zs[i], zs[erst]).getbbox()
                if not diff:
                    kacheln.append((Image.new("RGBA", (40, 30), (60, 60, 60, 255)), f"{i}= {erst}"))
                    continue
                if anim == "ruhe_gemalt":
                    kacheln.append((Image.new("RGBA", (70, 30), (60, 60, 60, 255)), f"{i}: {diff}"))
                    continue
                fl = (diff[2] - diff[0]) * (diff[3] - diff[1])
                if fl > 0.5 * zw * zh:
                    # großflächig (Atmen verschiebt den Körper): nur melden, plus Kopf 3-fach
                    kopf = (0, 0, zw, min(zh, zh // 3))
                    kacheln.append((auf_gruen(zs[i].crop(kopf), 3), f"{i} Kopf x3, Änderung {diff}"))
                else:
                    q = (max(0, diff[0] - 14), max(0, diff[1] - 14), min(zw, diff[2] + 14), min(zh, diff[3] + 14))
                    kacheln.append((auf_gruen(zs[i].crop(q), 3), f"{i} x3 {diff}"))
            else:
                kacheln.append((auf_gruen(zs[i], gross), f"{i} x{gross}"))
        teile, ganz = raum_aus_blatt(os.path.join(ordner, f"{blatt}__{anim}.png"), zell_h_blatt)
        if teile:
            wahl = [teile[len(teile) // 2]] if (sparsam or anim in ("talk_alt", "reden_pose")) else \
                [teile[j] for j in sorted({0, len(teile) // 3, 2 * len(teile) // 3, len(teile) - 1})]
            for j, t in enumerate(wahl):
                kacheln.append((t, f"Raum {j}"))
        kopf = f"{blatt} / {anim}: {len(folge)} Bilder, {len(einzel)} Zellen, {a.get('ms', 100)} ms, Folge {' '.join(str(i) for i in folge)}"
        zb = zeilen_bild(kacheln)
        bloecke.append((kopf, zb))
        if ganz is not None:
            schl = ganz.resize((64, 36)).tobytes()
            # nur einmal je deutlich anderem Raumbild
            if not any(sum(abs(p - q) for p, q in zip(schl[::7], g[::7])) < 6000 for g in ganz_gesehen.values()):
                ganz_gesehen[anim] = schl
                bloecke.append((f"Raum ganz bei {anim}", ganz))
    # Seiten bauen
    seiten, akt, hh = [], [], 0
    for kopf, im in bloecke:
        if akt and hh + im.height + 16 > 1900:
            seiten.append(akt); akt, hh = [], 0
        akt.append((kopf, im)); hh += im.height + 16
    if akt:
        seiten.append(akt)
    for n, s in enumerate(seiten, 1):
        hoch = sum(im.height + 16 for _, im in s)
        breit = max(max(im.width for _, im in s), 900)
        # rechts leeren Rand abschneiden
        seite = Image.new("RGBA", (breit, hoch), (20, 20, 20, 255))
        dr = ImageDraw.Draw(seite)
        y = 0
        for kopf, im in s:
            dr.text((2, y + 1), kopf[:300], fill=(255, 220, 120, 255))
            seite.paste(im, (0, y + 14)); y += im.height + 16
        bb = seite.convert("RGB").point(lambda v: 0 if v <= 22 else 255).getbbox()
        if bb:
            seite = seite.crop((0, 0, min(breit, bb[2] + 6), hoch))
        seite.convert("RGB").save(f"{ziel}_{n}.png")
        print(f"{ziel}_{n}.png", seite.size, [k.split(':')[0] for k, _ in s])


if __name__ == "__main__":
    main()
