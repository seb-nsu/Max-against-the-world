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
    "minka": [("walk", 8, list(range(8)), 60, True)],
}


def einbauen(fig: str) -> None:
    d = json.loads((R / f"game/daten/figuren/{fig}.json").read_text(encoding="utf-8"))
    W, H = d["bild"]
    tmp = Path(tempfile.mkdtemp())
    neue = []
    for name, n, folge, ms, schleife in FUNDE[fig]:
        q = Image.open(Q / f"{fig}_{name}.png").convert("RGBA")
        w, h = q.width // n, q.height
        s = Image.new("RGBA", (w * len(folge), h))
        for k, i in enumerate(folge):
            s.paste(q.crop((i * w, 0, i * w + w, h)), (k * w, 0))
        png = tmp / f"{fig}_{name}.png"
        s.save(png)
        png.with_suffix(".json").write_text(
            json.dumps({"bilder": len(folge), "ms": ms, "schleife": schleife, "bild": [w, h]}),
            encoding="utf-8",
        )
        neue.append((name, png.with_suffix(".json")))
    bericht = []
    Wb, Hb, anims = fe.bestehendes_blatt(fig)
    fe.zusammensetzen(fig, Wb, Hb, anims, neue, bericht, fest={n for n, _ in neue if n != "walk"})
    print("\n".join(bericht))


if __name__ == "__main__":
    for f in sys.argv[1:] or list(FUNDE):
        einbauen(f)
