"""Abspielfolgen aus der Animationsprüfung vom 10. Dezember 2026 (nur `folge`, kein Bild).

Max `talk_hand` ohne Naht und ohne pumpenden Pulli:

- Bild 1 (beide Hände vorn) hat einen anders gezeichneten, breiteren Kapuzenpulli und einen gekippten Rumpf;
  im Wechsel mit Bild 0 „pumpte“ der Pulli. Die Hand steht in beiden Bildern fast gleich: Bild 0 hält jetzt
  die Zeit von Bild 1 mit.
- Am Ende sprang die Hand von unten (Bild 5) ohne Zwischenbild nach weit vorn (Bild 0); jetzt führt Bild 4
  (Hand halb vorn) zurück.

Gilt für Max und den Käsemann (gleiches Sheet).

Sobek `kriechen` an Land: jede der vier Posen stand doppelt (0,0,1,1,2,2,3,3 zu 130 ms, also 260 ms je Pose), das
Kriechen am Nil hakte. Jetzt 0,1,2,3 zu 130 ms; tools/schritt.py misst die Schrittweite danach neu.

Aufruf: python3 tools/nacharbeit/folgen_animationspruefung.py  (danach python3 tools/schritt.py)
"""
import json
from pathlib import Path

SPIEL = Path(__file__).resolve().parents[2] / "game"
FOLGEN = {("max", "talk_hand"): [0, 0, 0, 0, 0, 2, 2, 3, 3, 4, 4, 4, 5, 5, 4],
          ("max_kaesemann", "talk_hand"): [0, 0, 0, 0, 0, 2, 2, 3, 3, 4, 4, 4, 5, 5, 4],
          ("sobek_land", "kriechen"): None}   # None: ohne Wiederholung, jedes Bild einmal

for (fid, anim), folge in FOLGEN.items():
    pfad = SPIEL / "daten" / "figuren" / f"{fid}.json"
    text = pfad.read_text(encoding="utf-8")
    d = json.loads(text)
    if folge is None:
        d["animationen"][anim].pop("folge", None)
    else:
        d["animationen"][anim]["folge"] = folge
    neu = json.dumps(d, indent=1, ensure_ascii=False) + "\n"   # Schreibweise wie figuren_einbau.py
    pfad.write_text(neu, encoding="utf-8")
    print(fid, anim, "geändert" if neu != text else "schon aktuell")
