"""Fertige Streifen (Lauf-Rig, Gesten) als Animation in ein bestehendes Figuren-Blatt einsetzen (Prio 1, 03.12.).

Nutzt die Funktionen aus tools/grafik_w3/figuren_einbau.py: das bestehende Blatt bleibt, gleichnamige Animationen
werden ersetzt, Gänge („walk“ u. a.) stehen mittig auf der Fußlinie des Stands, Gesten liegen dort, wo sie den
Stand am besten überdecken. Die Liste EINBAU unten ist die Quelle; das Skript lässt sich beliebig oft laufen,
weil es die gleichnamige Animation jedes Mal ersetzt.

Aufruf: python3 tools/animation_einbau.py [figur …]   (ohne Angabe: alle Einträge)
Danach: python3 tools/alles_pruefen.py --erzeugen (schreibt schritt_px neu).
"""
import json
import sys
import tempfile
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(WURZEL / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

fe.GAENGE |= {"rennen", "treppe", "rueckwaerts", "treppe_walk", "treppe_ab_walk"}   # wie Gänge: mittig auf der Fußlinie (schritt_zurueck nicht: Rumpf bleibt über dem Stand)
LR = WURZEL / "tools" / "lauf_rig" / "figuren"

# Figur: [(Animation, Streifen, Bilder, ms, Schleife)]
EINBAU = {
    # Max (Thread „Offene Grafik“, 5.12.): Füße kippen nur noch halb so weit (fuss_faktor 0.5), vorher stand der
    # hintere Schuh fast senkrecht auf der Spitze
    "max": [("walk", LR / "max" / "gehen2.png", 8, 60, True),
            # Treppe (9.12., Sebastian: Knie zu niedrig, Fuß sank in die Stufe): Füße per IK auf die Stufen,
            # eigener Gang abwärts; Bau und Tabelle für CQRaum in tools/lauf_rig/treppe_rig.py
            ("treppe_walk", LR / "max" / "treppe_auf.png", 16, 95, True),
            ("treppe_ab_walk", LR / "max" / "treppe_ab.png", 16, 95, True)],
    # Toadi (5.12.): der gemalte Lauf zeigte in drei von acht Bildern nur ein Bein und tauschte nah/fern; jetzt
    # Teile-Rig mit dem Meshy-Rennclip (tools/lauf_rig/figuren/toadi, Streifen „rennen2“)
    "toadi": [("walk", LR / "toadi" / "rennen2.png", 8, 75, True)],
    "kommissar": [("walk", LR / "kommissar" / "gehen2.png", 8, 100, True)],
    # Prüffund 1217 (13.12.): ohne Querlinie unter der Weste, je Fuß ein Pantoffel (schuh_muster)
    # sitcom_vater walk kommt seit 13.12.2026 aus tools/lauf_rig/scher_gang.py (prueffunde_animation nr_1218), nicht aus gehen3
    "sitcom_vater": [("walk", LR / "sitcom_vater" / "gehen3.png", 8, 110, True)],
    # Stand schaut nach links: Rig auf dem gespiegelten Stand, Bilder einzeln zurückgespiegelt
    "dr_werbepause": [("rennen", LR / "dr_werbepause" / "rennen3_links.png", 8, 80, True)],
    # Rollt auf Rädern (R5-AN-65): Roll-Streifen aus tools/grafik_w3/hausmeister_rollen.py als Gang
    # Finale (PF-F06/F07): Oma mit „elderly shaky walk“, Mutter mit „walking woman“
    "oma": [("walk", LR / "oma" / "gehen2.png", 8, 120, True)],
    "mutter": [("walk", LR / "mutter" / "gehen2.png", 8, 95, True)],
    # Zeldina im Finale (PF-F14, Kleid ohne Umzugskarton): Rig aus Zeldinas Welt-1-Rig, Clip „casual walk“
    "zeldina_finale": [("walk", LR / "zeldina_finale" / "gehen3.png", 8, 100, True)],
    # Welt 2 (PC-Liste Zeile 24, R5-AN-68): Leonidas tritt vor dem Wurf rückwärts aus der Bahn. Rückwärts = sein
    # Gang (Clip max_gang) in umgekehrter Bildfolge, so stehen die Füße beim Rückwärtsgehen fest (4.12., Sebastian:
    # der Clip „step back“ als Schleife rutschte)
    "leonidas": [("walk", LR / "leonidas" / "gehen2.png", 8, 100, True),
                 ("rueckwaerts", LR / "leonidas" / "rueckwaerts.png", 8, 100, True)],
    # Cicero (10.12., Sebastian „brauchen wir zusätzliche Animationen, wenn er so redet?“): drei Redegesten
    # aus einem NB3-Posenbogen (Arme ausbreiten, ins Volk zeigen, Rolle schwenken), Einsatz in der
    # Hintergrund-Rede (tools/hintergrund_rede.py)
    "cicero": [("redegesten", WURZEL / "tools/nacharbeit/quellen/cicero_redegesten.png", 3, 120, False)],
    "hausmeister": [("walk", WURZEL / "game/grafik/ambiente/w3_hausmeister_rollen.png", 6, 110, True)],
}
# Figuren, die nach dem Einbau das Blatt einer anderen Figur bekommen (Finale, PC-Liste Zeile 23:
# Modell 08/15 nutzt Grafik und Gang des Hausmeisters)
KOPIE = {"modell_0815": "hausmeister"}


def main():
    nur = sys.argv[1:] or list(EINBAU)
    for fig in [f for f in nur if f in EINBAU]:
        W, H, anims = fe.bestehendes_blatt(fig)
        with tempfile.TemporaryDirectory() as tmp:
            neue = []
            for name, png, n, ms, schleife in EINBAU[fig]:
                j = Path(tmp) / f"{name}.json"
                (Path(tmp) / f"{name}.png").write_bytes(Path(png).read_bytes())
                j.write_text(json.dumps({"bilder": n, "ms": ms, "schleife": schleife}))
                neue.append((name, j))
            bericht = []
            fe.zusammensetzen(fig, W, H, anims, neue, bericht)
            print("\n".join(bericht))
    for ziel, quelle in KOPIE.items():
        if not sys.argv[1:] or quelle in nur or ziel in nur:
            for teil in ("grafik/figuren/{}.png", "daten/figuren/{}.json"):
                (fe.SPIEL / teil.format(ziel)).write_bytes((fe.SPIEL / teil.format(quelle)).read_bytes())
            print(ziel, "= Blatt von", quelle)


if __name__ == "__main__":
    main()
