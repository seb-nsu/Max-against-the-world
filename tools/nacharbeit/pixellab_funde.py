"""Animationsfunde der Vollprüfung vom 24.12.2026 mit PixelLab nachgezeichnet (Sebastian 24.12.: „Ja, alle
mit PixelLab“). Liste: /mnt/project-files/animationsfunde-2026-12-24/stufe-b/kosten-stufe-b.md.

Verfahren je Geste: Endpose aus dem Stand mit inpaint_image_pro_flash (nur Arm, Hand und Gegenstand neu, der
Rest bleibt Pixel für Pixel der Stand), Zwischenbilder mit animate_image_pixminimax, Anfang und Ende gepinnt.
Die fertigen Bilder liegen als Streifen unter quellen/pixellab_funde/<figur>_<geste>.png (Zellen wie im
Spielblatt); dieses Skript setzt sie mit der Folge unten ins Blatt. Wiederholbar.

    python3 tools/nacharbeit/pixellab_funde.py [figur ...]
"""
import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

Q = Path(__file__).parent / "quellen/pixellab_funde"

# Figur → [(Geste, Bilder im Streifen, Folge, ms, Schleife)]
FUNDE = {
    "orakel_oma": [
        # A: Handschuh schwebte ohne Arm, Schnittkante quer durch die Figur (W3_KUCH_ORA_0160)
        ("stirn", 5, [0, 1, 2, 3, 4, 4, 4, 4, 4, 3, 2, 1, 0], 120, False),
        # B: Unterarm abgeschnitten, nicht mit der Schulter verbunden (W3_KUCH_ORA_0050)
        ("zum_regal", 5, [0, 1, 2, 3, 4, 4, 4, 4, 4, 3, 2, 1, 0], 120, False),
    ],
    # A: Gang gleitet, Beine ausgefranst, Schritt viel zu kurz (walk war per Code gedreht)
    "minka": [("walk", 8, list(range(8)), 50, True)],
    # A: Waldemar sprang in die Sitzpose, Wanne rutschte, dicke Umrisse in 1/3/5 (W1_BRUE_WAL_0960).
    # Bild 0 Stand, 1–8 hinsetzen (Wanne als leere PixelLab-Wanne dahinter), 9–16 Plantschen.
    "waldemar": [
        ("fussbad", 17, list(range(9)) + list(range(9, 17)) * 2, 120, False),
        # B: Zeichenstil wechselte (dicke Konturen, Weste höher); neu aus dem Stand, Bild 0 = Stand
        ("musical", 7, [0, 1, 2, 3, 4, 4, 3, 3, 4, 4, 5, 6], 130, True),  # Kopf war geteilt, Faust gekappt (Sebastian 24.12.); Fenster jetzt mit ganzem Kopf
        ("regelbuch", 12, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 4, 5, 6, 7, 8, 9, 10, 11, 4, 3, 2, 1], 130, True),  # Buch schwebte (Sebastian 24.12.); beide Hände halten es
    ],
    # A: Max sprang in die Sitzpose, Beine und Pulli anders als im Stand (welt_4.gd, „sitzen“).
    # Sitzpose per edit_image_pro_flash aus dem Stand, Zwischenbilder pixminimax Stand → Sitz.
    "max": [
        ("hinsetzen", 9, [0, 0, 1, 2, 3, 4, 5, 6, 7, 8, 8, 8], 110, False),
        # A: drei Zeichenstile, Hand ohne Arm, Scheibe abgeschnitten (W2_FINA_NAR_0120 ff.). Bild 0–13 pixminimax
        # in zwei Teilen (Stand → Scheibe vor dem Bauch → Wurf), 14–17 die alten Bilder 9–12 (Auslaufen zum Stand).
        ("diskus", 18, list(range(15)) + [14, 15, 16, 17, 17], 100, False),
        ("heisser_sand", 13, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 1, 0], 80, False),  # Sandwolke und Gesicht sprangen; hüpft jetzt von Fuß zu Fuß
        ("fallen", 8, [0, 1, 2, 3, 3, 3, 5, 6, 7, 6, 6], 100, False),  # Kapuze wuchs plötzlich über den Kopf (Bild 4 entfällt)
        ("vom_boden_aufstehen", 9, [0, 0, 1, 2, 3, 4, 5, 6, 6, 7, 7, 7, 8], 130, False),  # beginnt im selben Bild, mit dem fallen endet; Hautton und Abzeichen
        ("zeitlupe", 10, [0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 5, 5, 5, 6, 6, 7, 7, 7, 8, 8, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 9, 0, 0, 0], 120, False),  # braune Hände, weiße Schuhkappen, Abzeichen in Hautfarbe
        ("bohne", 13, [0, 0, 1, 1, 2, 2, 3, 4, 5, 6, 6, 7, 8, 9, 10, 10, 10, 11, 12, 12], 120, False),  # Bohne und Hand waren ein brauner Fleck, Gesicht verschmiert
    ],
    # Stufe B, Zwischenbilder (pixminimax, je Übergang 4 Bilder, Enden gepinnt; Bilder 1–3 genommen)
    # B: drei Posen ohne Zwischenbilder
    "aegypter": [
        ("reden_pose", 9, [0, 0, 0, 0, 3, 4, 5, 1, 6, 7, 8, 2, 2, 2, 2, 8, 7, 6, 1, 5, 4, 3], 110, True),
    ],
    # B: sechs Posen ohne Übergänge, Kelle wechselt die Hand
    "alwin": [
        ("kochbuch", 14, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 6, 7, 8, 9, 10, 11, 12, 13, 6, 5, 4, 3, 2, 1], 130, True),  # Buch schwebte, Kelle wechselte die Hand
    ],
    # B: zwei Posen im harten Wechsel
    "beamter_2": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 7], 130, True),  # Stempel wechselte die Hand
    ],
    # B: zwei Posen im harten Wechsel
    "cicero": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 7], 140, True),  # ein Bild in anderem Stil
    ],
    # B: Sprung vom Stand in die Fächerhaltung
    "faecherwedler": [
        ("faecheln", 12, [8, 9, 10, 11, 0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 11, 10, 9], 110, True),
    ],
    # B: Gerät verschwindet, Brille ohne Übergang
    "fbi_agent": [
        ("brille", 9, [0, 0, 6, 7, 8, 1, 1, 2, 2, 2, 2, 2], 120, False),
    ],
    # B: Sprung aus dem Lauf in die Redehaltung
    "hermes": [
        ("reden_pose_ein", 5, [1, 2, 3, 4, 0], 130, False),
    ],
    # B: Handtuch springt von der Schulter
    "humbert": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 7], 110, True),  # aus dem Stand mit richtigem Krug (Sebastian 24.12.)
        ("polieren", 16, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 10, 9, 8, 9, 10, 11, 10, 9, 8, 9, 10, 11, 12, 13, 14, 15], 130, True),  # derselbe Krug in jedem Bild
    ],
    # B: Zwischenbilder 1 und 4 unscharf, ersetzt
    "philosoph": [
        ("laterne_putzen", 12, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 10, 9, 10, 11, 10, 9, 10, 11, 10, 9, 10, 11, 10, 9, 10, 11, 10, 8, 7, 6, 5, 4, 3, 2, 1, 0], 120, False),  # Lampe war ein hautfarbener Klumpen
    ],
    # B: zwei Bilder ohne Zwischenbild, Stiefel aus Bild 0
    "super_siegfried": [
        ("salutieren", 5, [0, 0, 2, 3, 4, 1, 1, 1, 1, 1, 4, 3, 2, 0, 0], 120, False),
        ("zurueckschweben", 12, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0], 130, False),  # Umhang war ein Kasten
    ],
    # B: drei Posen ohne Übergang
    "tiro": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 7], 130, True),  # Brett sprang nach vorn und hinten
    ],
    # B: Amboss ohne Übergang vom Stand
    "dr_werbepause": [
        ("amboss", 5, [0, 2, 3, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 100, False),
    ],
    # Stufe B, neu aus dem Stand (pixminimax 8 Bilder, Anfang und Ende = Stand); Bild 0 ist der Stand
    "smaugi": [
        ("staubwedel", 8, [0, 1, 2, 3, 4, 5, 6, 7], 110, True),  # B: staubwedel ohne Schattierung, dicke Konturen
    ],
    "goblin_1": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 7], 110, True),  # B: weicher gezeichnet, Hacke grau
    ],
    "goblin_2": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 7], 130, True),  # B: Stil weicher, Tasse andersfarbig
    ],
    "hieron": [
        ("finger_trommeln", 8, [0, 1, 2, 3, 4, 5, 6, 7, 0, 1, 2, 3, 4, 5, 6, 7, 0], 120, False),  # B: Mantelsaum schwarz statt Goldborte
        ("ungeduld", 12, [0, 1, 2, 3, 0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 8, 9, 10, 11, 0], 120, False),  # doppelter Arm, Goldborte fehlte
    ],
    "zeldina": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 7], 110, True),  # B: Hand blaugrau, Unterrock grün
        ("kiste_schwert", 12, [0, 1, 2, 3, 4, 4, 5, 6, 7, 8, 9, 9, 10, 10, 10, 11, 11, 11, 11, 9, 8, 7, 6, 5, 4, 4, 3, 2, 1, 0], 110, False),  # Figur schrumpfte in Bild 1, Schwert drehte sich im Sprung
    ],
    "moderwort": [
        ("niesen", 8, [0, 1, 2, 3, 4, 5, 6, 7, 0], 90, False),  # B: Bild 5 mit drei Händen
        ("nase_putzen", 8, [0, 1, 2, 3, 4, 5, 6, 7], 120, True),  # B: Taschentuch hautgrün
    ],
    "schreiber": [
        ("reden_pose", 8, [0, 1, 2, 3, 4, 5, 6, 7], 150, True),  # Stift wechselte die Hand, zwei Stifte in Bild 0
    ],
    "sitcom_vater": [
        ("dose_umklammern", 8, [0, 1, 2, 3, 4, 4, 4, 4, 5, 6, 7, 0], 110, False),  # zwei verschiedene Gesichter
        ("dose_streicheln", 12, [0, 1, 2, 3, 4, 5, 6, 7, 8, 7, 6, 5, 6, 7, 8, 9, 10, 11, 0], 130, False),  # zwei Bilder mit verschiedenen Gesichtern, Pantoffel gekappt
    ],
    "klon": [
        ("werfen", 14, [0, 1, 2, 3, 3, 3, 4, 5, 6, 7, 8, 9, 10, 11, 11, 11, 11, 12, 13, 0, 0], 120, False),  # drei Arme kurz vor Schluss (Sebastian 24.12.); der Becher bleibt in der nahen Hand
    ],
    "loewe": [
        ("talk", 6, [0, 1, 2, 3, 4, 5], 130, True),  # Maul bewegte sich nicht
    ],
    "rebellin": [
        ("karton", 5, [0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0], 110, False),  # weicher gezeichnet als der Stand, Haut fleckig
    ],
    "archimedes_handtuch": [
        ("heureka", 8, [0, 1, 2, 3, 4, 5, 6, 7], 70, True),  # Oberkörper starr, hinteres Bein flach braun
    ],
    "kalle": [
        ("kabel", 11, [0, 1, 2, 3, 4, 5, 6, 7, 7, 8, 9, 9, 10, 10, 10, 9, 9, 10, 10, 10, 9, 9, 8, 7, 7, 6, 5, 4, 3, 2, 1, 0], 110, False),  # Kiste kam aus dem Nichts, Hand abgeschnitten, doppeltes Kabel; stellt die Kiste jetzt ab und nimmt sie wieder mit
    ],
    "huhn": [
        ("springen", 11, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 90, False),  # Beine abgeschnitten, sprang ohne Zwischenbilder; Sprungangaben in SPRUNG
    ],
    "mutti": [
        ("talk", 2, [0, 1, 1, 0], 150, True),  # Farben der Schürze und Schwarz des Schneebesens wechselten
        ("herunterfahren", 3, [0, 0, 1, 0, 1, 1, 2, 2], 150, False),  # Farben der Schürze wechselten
    ],
    "hausmeister": [
        ("spuelen", 4, [0, 1, 2, 3], 140, True),  # Mopp war gerade abgeschnitten
    ],
    # Stufe B, lose Teile: neu aus dem Stand (pixminimax, Anfang und Ende = Stand); Bild 0 ist der Stand
    "gerd_glueck": [
        ("winken", 12, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 0], 100, False),  # B: winkende Hand kam als Klumpen ohne Arm unter der Jacke hervor
        ("blister", 5, [0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0], 100, False),  # sprang ohne Zwischenbilder, Wellenmuster flackerte auf der Jacke, zweites Preisschild
        ("reden_arme", 5, [0, 1, 2, 3, 4, 4, 4, 4, 4, 4, 4, 3, 2, 1, 0], 100, False),  # sprang ohne Zwischenbilder, Wellenmuster flackerte auf der Jacke
    ],
    "kommissar": [
        ("reden_finger", 8, [0, 1, 2, 3, 4, 5, 6, 7, 0], 120, False),  # B: Zigarre verschwand in Bild 1, Mantel verwaschen
    ],
    "schmied": [
        ("schweiss_abwischen", 8, [0, 1, 2, 3, 4, 5, 6, 7, 0], 110, False),  # B: blaue Flecken auf der Schürze, freie Reste in Bild 4
        ("haemmern", 10, [0, 1, 2, 3, 4, 5, 6, 6, 7, 8, 8, 9, 0, 0], 100, True),  # Hammer wechselte die Hand; Bild 8 ist der Aufschlag (AUFSCHLAG_BILD in room_schmiede.gd)
    ],
    "zombie": [
        ("verbeugen", 8, [0, 1, 2, 3, 4, 5, 6, 7, 0], 100, False),  # B: Lücke im Ellenbogen beim Vorbeugen
        ("aufstehen", 13, [0, 0, 0, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 12], 110, False),  # Sprung von der Hand an der Schulter zum Zeigen, zweiter Erdhaufen, gerade Schnittkanten
        ("ins_grab", 13, [12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 2, 1, 0, 0, 0], 110, False),  # wie aufstehen, rückwärts
    ],
    "maklerin": [
        ("notieren_reden", 10, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 2, 1], 140, True),  # drei Hände
    ],
}


def _kaesemann(png: Path, name: str, w: int) -> None:
    """Dieselbe Geste fürs Käsemann-Blatt (Max mit Maske und Umhang, tools/grafik_w4/kaesemann.py je Bild)."""
    sys.path.insert(0, str(R / "tools" / "grafik_w4"))
    import kaesemann as K  # noqa: E402

    s = np.asarray(Image.open(png).convert("RGBA")).copy()
    for i in range(s.shape[1] // w):
        b = s[:, i * w:(i + 1) * w]
        o = b.copy()
        K.umhang(b, 0)
        K.maske(b, o, None)  # Augensuche auf dem Kopf; AUGE_FEST zählt nach max.json, nicht nach dem Streifen
    Image.fromarray(s).save(png)


# Sprung (cq_figur.gd, _springen_mit_bildern): erstes und letztes Flugbild, Körpermitte je Bild
SPRUNG = {("huhn", "springen"): {"flug": [4, 8], "mitte_x": [32] * 11}}


# Nur Farben geändert: gleiche Bildzahl, die Zellen werden an Ort und Stelle ersetzt. Das Einsetzen
# über fe.zusammensetzen würde „talk“ als „rede_geste“ daneben ablegen.
AN_ORT = {("mutti", "talk"), ("mutti", "herunterfahren")}


def _an_ort(fig: str, name: str, n: int) -> None:
    d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
    (w, h), a = d["bild"], d["animationen"][name]
    assert a["bilder"] == n, (fig, name)
    p = R / f"game/grafik/figuren/{fig}.png"
    blatt = Image.open(p).convert("RGBA")
    sp = int(d.get("spalten", blatt.width // w))
    q = Image.open(Q / f"{fig}_{name}.png").convert("RGBA")
    for i in range(n):
        z, s = divmod(a["von"] + i, sp)
        blatt.paste(q.crop((i * w, 0, i * w + w, h)), (s * w, z * h))
    blatt.save(p)
    print(f"{fig}/{name}: {n} Bilder an Ort und Stelle")


# Auge je Bild (y, x) in Max' „benutzen“: Die Suche nahm in Bild 3 und 5 eine Haarsträhne, die Maske saß auf der Stirn
BENUTZEN_AUGE = {1: (43, 205), 2: (43, 206), 3: (42, 209), 4: (42, 210), 5: (43, 208), 6: (43, 207)}


def kaesemann_benutzen() -> None:
    """Käsemann „benutzen“ aus Max' Bildern (Beine aus dem Stand, r6_max.py), an Ort und Stelle."""
    sys.path.insert(0, str(R / "tools" / "grafik_w4"))
    import kaesemann as K  # noqa: E402

    def blatt(fig):
        d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
        p = R / f"game/grafik/figuren/{fig}.png"
        b = np.asarray(Image.open(p).convert("RGBA")).copy()
        (w, h), a = d["bild"], d["animationen"]["benutzen"]
        sp = int(d.get("spalten", b.shape[1] // w))
        zellen = []
        for i in range(a["bilder"]):
            z, c = divmod(a["von"] + i, sp)
            zellen.append(b[z * h:(z + 1) * h, c * w:(c + 1) * w])
        return p, b, zellen

    _, _, quelle = blatt("max")
    p, b, ziel = blatt("max_kaesemann")
    assert len(quelle) == len(ziel)
    for i in range(1, len(quelle)):  # Bild 0 ist der Stand
        o = quelle[i].copy()
        n = o.copy()
        K.umhang(n, 0)
        K.maske(n, o, BENUTZEN_AUGE[i])
        ziel[i][:] = n
    Image.fromarray(b).save(p)
    print(f"max_kaesemann/benutzen: {len(quelle) - 1} Bilder an Ort und Stelle")


def einbauen(fig: str) -> None:
    d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
    W, H = d["bild"]
    tmp = Path(tempfile.mkdtemp())
    neue = []
    for name, n, folge, ms, schleife in FUNDE[fig]:
        if (fig, name) in AN_ORT:
            _an_ort(fig, name, n)
            continue
        q = Image.open(Q / f"{fig}_{name}.png").convert("RGBA")
        w, h = q.width // n, q.height
        s = Image.new("RGBA", (w * len(folge), h))
        for k, i in enumerate(folge):
            s.paste(q.crop((i * w, 0, i * w + w, h)), (k * w, 0))
        if (w, h) != (W, H):  # Zelle des Blatts ist inzwischen eine andere: unten Mitte anlegen
            t = Image.new("RGBA", (W * len(folge), H))
            for k in range(len(folge)):
                t.paste(s.crop((k * w, 0, k * w + w, h)), (k * W + W // 2 - w // 2, H - h))
            s, w, h = t, W, H
        png = tmp / f"{fig}_{name}.png"
        s.save(png)
        png.with_suffix(".json").write_text(
            json.dumps({"bilder": len(folge), "ms": ms, "schleife": schleife, "bild": [w, h]}),
            encoding="utf-8",
        )
        neue.append((name, png.with_suffix(".json")))
    if not neue:
        return
    bericht = []
    Wb, Hb, anims = fe.bestehendes_blatt(fig)
    fe.zusammensetzen(fig, Wb, Hb, anims, neue, bericht, fest={n for n, _ in neue if n != "walk"})
    for (f, name), angaben in SPRUNG.items():
        if f == fig:
            jp = R / f"game/daten/figuren/{fig}.json"
            d = json.loads(jp.read_text(encoding="utf-8"))
            d["animationen"][name].update(angaben)
            jp.write_text(json.dumps(d, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    if fig == "max":
        # Der Käsemann hat nur die Bewegungen, die er im Spiel macht (r6_kaesemann_klein.py)
        kneue = []
        _, _, kda = fe.bestehendes_blatt("max_kaesemann")
        for name, j in neue:
            if name not in kda:
                continue
            png = tmp / f"max_kaesemann_{name}.png"
            png.write_bytes(j.with_suffix(".png").read_bytes())
            _kaesemann(png, name, Wb)
            # Folge im Streifen wie oben; die Maske je Bild gilt für Bild k des Streifens
            png.with_suffix(".json").write_text(j.read_text(encoding="utf-8"), encoding="utf-8")
            kneue.append((name, png.with_suffix(".json")))
        if not kneue:
            print("\n".join(bericht))
            return
        Wk, Hk, kanims = fe.bestehendes_blatt("max_kaesemann")
        fe.zusammensetzen("max_kaesemann", Wk, Hk, kanims, kneue, bericht, fest={n for n, _ in kneue})
    print("\n".join(bericht))


if __name__ == "__main__":
    for f in sys.argv[1:] or list(FUNDE):
        einbauen(f)
        if f == "max":
            kaesemann_benutzen()
