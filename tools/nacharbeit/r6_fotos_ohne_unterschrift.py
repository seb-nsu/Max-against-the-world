#!/usr/bin/env python3
"""Abspann-Fotos: gemalte Unterschrift aus dem weißen Rand nehmen (Review 23.12.2026, R6-FI-10).

Die Unterschrift steht seitdem als Text über dem Foto (UI_FI_FOTO_* in ui.csv, finale.gd), damit sie in jeder Sprache
stimmt. Die Quellbögen zum Neubauen liegen nicht im Repo, darum wird hier nur der Rand mit seiner eigenen Farbe gefüllt.

Aufruf: python3 tools/nacharbeit/r6_fotos_ohne_unterschrift.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

ORDNER = Path(__file__).resolve().parents[2] / "game/grafik/einblendungen"
RAND = (240, 234, 220)

for pfad in sorted(ORDNER.glob("abspann_foto_*.png")):
    bild = Image.open(pfad).convert("RGB")
    ImageDraw.Draw(bild).rectangle((32, 314, 607, 350), fill=RAND)
    bild.save(pfad)
