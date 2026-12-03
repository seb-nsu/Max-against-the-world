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

fe.GAENGE |= {"rennen", "treppe", "schritt_zurueck"}   # wie Gänge: mittig auf der Fußlinie
LR = WURZEL / "tools" / "lauf_rig" / "figuren"

# Figur: [(Animation, Streifen, Bilder, ms, Schleife)]
EINBAU = {
    "kommissar": [("walk", LR / "kommissar" / "gehen2.png", 8, 100, True)],
    "sitcom_vater": [("walk", LR / "sitcom_vater" / "gehen2.png", 8, 110, True)],
    # Stand schaut nach links: Rig auf dem gespiegelten Stand, Bilder einzeln zurückgespiegelt
    "dr_werbepause": [("rennen", LR / "dr_werbepause" / "rennen2_links.png", 8, 80, True)],
}


def main():
    nur = sys.argv[1:] or list(EINBAU)
    for fig in nur:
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


if __name__ == "__main__":
    main()
