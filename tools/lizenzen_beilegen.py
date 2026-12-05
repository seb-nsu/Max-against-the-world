#!/usr/bin/env python3
"""Lizenztexte neben einen fertigen Build legen (Codex-Review 05.12.2026).

Die Schriften (SIL OFL), Godot und Popochiu (MIT) verlangen, dass ihr Lizenztext mit dem Spiel
weitergegeben wird. Dieses Skript kopiert aus licenses/ alles, was im Spiel steckt, in einen
Unterordner „lizenzen“ des Build-Ordners, dazu eine kurze Übersicht. Die Entwicklungs-Addons
(GdUnit4, Aseprite Wizard, godot-ai) sind nicht im Export und bleiben draußen.

Aufruf: python3 tools/lizenzen_beilegen.py build/web [build/windows ...]
Die Workflows testbuild.yml und web.yml rufen es nach dem Export auf.
"""
import shutil
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
QUELLE = WURZEL / "licenses"

# Datei in licenses/ → wofür sie gilt
IM_SPIEL = {
    "godot-LICENSE.txt": "Godot Engine 4.7.2 (MIT)",
    "godot-COPYRIGHT.txt": "Godot Engine: mitgelieferte Drittbibliotheken",
    "popochiu-LICENSE.txt": "Popochiu 2.2.1 (MIT)",
    "nunito-OFL.txt": "Schrift Nunito (SIL Open Font License 1.1)",
    "pixelify-sans-OFL.txt": "Schrift Pixelify Sans (SIL Open Font License 1.1)",
    "dejavu-LICENSE.txt": "Schrift CQ Symbole aus DejaVu Sans (Bitstream-Vera-Lizenz)",
}


def beilegen(ziel: Path) -> None:
    ordner = ziel / "lizenzen"
    ordner.mkdir(parents=True, exist_ok=True)
    zeilen = ["Couch Quest – Lizenzen der mitgelieferten Fremdteile", ""]
    for datei, wofuer in IM_SPIEL.items():
        shutil.copy2(QUELLE / datei, ordner / datei)
        zeilen.append(f"{datei}: {wofuer}")
    (ordner / "LIESMICH.txt").write_text("\n".join(zeilen) + "\n", encoding="utf-8")


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        return 2
    fehlt = [d for d in IM_SPIEL if not (QUELLE / d).exists()]
    if fehlt:
        print("Lizenztext fehlt in licenses/: " + ", ".join(fehlt))
        return 1
    for arg in sys.argv[1:]:
        beilegen(Path(arg))
        print(f"Lizenzen beigelegt: {arg}/lizenzen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
