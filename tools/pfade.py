"""Pfade außerhalb des Repos an einer Stelle (Umzug nach Spiele-Basis, 04.12.2026).

Die Grafik-Quellen liegen nicht im Repo, sondern unter Spiele-Basis/assets/max:
  quelle/      Bögen, Bewegungen, Posen, Nacharbeit je Welt (früher Grafiken/assets) und 3d/ (Meshy, Rigs)
  generiert/   Rohausgaben, z. B. gemini/welt-4 (früher Grafiken/Welt 4)
  referenzen/  Konzeptbilder, Review-Belege

Umgebungsvariable CQ_ASSETS überschreibt den Ort (z. B. in der Cloud oder auf einem zweiten Rechner).
"""
import os
from pathlib import Path

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
ASSETS = Path(os.environ.get("CQ_ASSETS", "E:/Claude/Spiele-Basis/assets/max"))
QUELLE = ASSETS / "quelle"
DREI_D = QUELLE / "3d"
GENERIERT = ASSETS / "generiert"
GEMINI = GENERIERT / "gemini"
REFERENZEN = ASSETS / "referenzen"
