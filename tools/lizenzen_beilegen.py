#!/usr/bin/env python3
"""Lizenztexte neben einen fertigen Build legen (Codex-Review 05.12.2026).

Die Schriften (SIL OFL), Godot und Popochiu (MIT) verlangen, dass ihr Lizenztext mit dem Spiel
weitergegeben wird. Dieses Skript kopiert aus licenses/ alles, was im Spiel steckt, in einen
Unterordner „lizenzen“ des Build-Ordners, dazu eine kurze Übersicht. Die Entwicklungs-Addons
(GdUnit4, Aseprite Wizard, godot-ai) sind nicht im Export und bleiben draußen.

Aufruf: python3 tools/lizenzen_beilegen.py build/web [build/windows ...]
Die Workflows testbuild.yml und web.yml rufen es nach dem Export auf.

Ohne Ordner schreibt es game/daten/lizenzen.json (CX-4: Lizenzen auch im Spiel, Reiter
„Lizenzen“ in den Optionen); mit --pruefen meldet es nur, ob die Datei veraltet ist
(tools/alles_pruefen.py). Die Datei ist erzeugt, nie von Hand bearbeiten.
"""
import json
import shutil
import sys
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
QUELLE = WURZEL / "licenses"
IM_SPIEL_JSON = WURZEL / "game" / "daten" / "lizenzen.json"

# Datei in licenses/ → wofür sie gilt
IM_SPIEL = {
    "godot-LICENSE.txt": "Godot Engine 4.7.2 (MIT)",
    "godot-COPYRIGHT.txt": "Godot Engine: mitgelieferte Drittbibliotheken",
    "popochiu-LICENSE.txt": "Popochiu 2.2.1 (MIT)",
    "nunito-OFL.txt": "Schrift Nunito (SIL Open Font License 1.1)",
    "pixelify-sans-OFL.txt": "Schrift Pixelify Sans (SIL Open Font License 1.1)",
    "dejavu-LICENSE.txt": "Schrift CQ Symbole aus DejaVu Sans (Bitstream-Vera-Lizenz)",
    "ki-werkzeuge.txt": "KI-Werkzeuge: Gemini, Meshy, Fish Audio, ACE-Step, Claude",
}


def beilegen(ziel: Path) -> None:
    ordner = ziel / "lizenzen"
    ordner.mkdir(parents=True, exist_ok=True)
    zeilen = ["Couch Quest – Lizenzen der mitgelieferten Fremdteile", ""]
    for datei, wofuer in IM_SPIEL.items():
        shutil.copy2(QUELLE / datei, ordner / datei)
        zeilen.append(f"{datei}: {wofuer}")
    (ordner / "LIESMICH.txt").write_text("\n".join(zeilen) + "\n", encoding="utf-8")


def spiel_daten() -> str:
    """Inhalt von game/daten/lizenzen.json: je Fremdteil Name und voller Lizenztext."""
    teile = [{"datei": datei, "name": wofuer,
              "text": (QUELLE / datei).read_text(encoding="utf-8").replace("\r\n", "\n").strip()}
             for datei, wofuer in IM_SPIEL.items()]
    return json.dumps({"teile": teile}, ensure_ascii=False, indent=1) + "\n"


def main() -> int:
    fehlt = [d for d in IM_SPIEL if not (QUELLE / d).exists()]
    if fehlt:
        print("Lizenztext fehlt in licenses/: " + ", ".join(fehlt))
        return 1
    ordner = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not ordner:
        inhalt = spiel_daten()
        alt = IM_SPIEL_JSON.read_text(encoding="utf-8") if IM_SPIEL_JSON.exists() else ""
        if "--pruefen" in sys.argv:
            if alt != inhalt:
                print("game/daten/lizenzen.json veraltet: python3 tools/lizenzen_beilegen.py")
                return 1
            return 0
        if alt != inhalt:
            IM_SPIEL_JSON.write_text(inhalt, encoding="utf-8", newline="\n")
        print(f"geschrieben: {IM_SPIEL_JSON.relative_to(WURZEL)}")
        return 0
    for arg in ordner:
        beilegen(Path(arg))
        print(f"Lizenzen beigelegt: {arg}/lizenzen")
    return 0


if __name__ == "__main__":
    sys.exit(main())
