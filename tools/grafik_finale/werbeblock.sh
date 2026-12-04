#!/bin/bash
# Werbeblock (PF-G10): drei Gemini-Bilder aus dem Chat (Prompts: /mnt/project-files/textdurchgang/werbeblock-prompts.md)
# auf 640×360 mit gemeinsamer Palette (40 Farben). Spiel: Spiel.werbeblock_zeigen().
# Aufruf: bash tools/grafik_finale/werbeblock.sh <ordner mit pf_g10_*.png>
set -e
Q=${1:-/mnt/project-files/prio1/quellen_031220/werbeblock}
cd "$(dirname "$0")/../.."
PAL=$(mktemp --suffix .hex)
python3 tools/pixelieren.py --palette-bestimmen "$PAL" --farben 40 "$Q"/pf_g10_milch.png "$Q"/pf_g10_kuh.png "$Q"/pf_g10_preisschild.png
for n in milch kuh preisschild; do
  python3 tools/pixelieren.py "$Q/pf_g10_$n.png" "game/grafik/werbeblock/pf_g10_$n.png" 640 360 --palette "$PAL"
done
