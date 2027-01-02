#!/usr/bin/env python3
"""Lippensynchronisierung Stufe 1: Mundstufen aus der Lautstärke jeder Aufnahme (Review 21.11.,
Kapitel 3.4; Entscheidung Sebastian 2.12.: kommt mit der Vertonung).

Schreibt zwei erzeugte Dateien (nie von Hand bearbeiten):

- game/daten/mund/<sprache>.json: je Sprechblase eine Ziffernfolge, ein Zeichen je SCHRITT_MS
  Millisekunden: 0 = Mund zu, 1 = halb, 2 = offen. Grundlage ist die Lautstärke (RMS) im Fenster,
  bezogen auf die lauten Stellen derselben Aufnahme, damit leise und laute Sprecher gleich
  behandelt werden. Kurze Lücken (ein Schritt) werden geschlossen, damit der Mund nicht flattert.
- game/daten/mund/figuren.json: je Figur, welche Bilder von talk zu welcher Stufe gehören.
  Figuren mit drei von Hand gesetzten Mundstufen (tools/mund_hand.py: talk = Ruhebild 0 und 1 je
  mit zu, halb, offen) bekommen „stufen“ (zwei Atemlagen mit je drei Bildnummern). Alle anderen
  bekommen „zu“: das talk-Bild, das dem Ruhebild am nächsten ist (Mund zu); bei den Stufen 1 und 2
  läuft ihre talk-Schleife wie bisher, bei 0 steht sie auf diesem Bild.

Aufruf: python3 tools/mund_kurve.py [--sprache de] [--pruefen]
Mit --pruefen nur melden, ob eine Aufnahme ohne Kurve ist oder umgekehrt (tools/alles_pruefen.py).
Braucht ffmpeg zum Lesen der Ogg-Dateien.
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mund_hand import FOLGE, ZELLEN  # noqa: E402
from reden_mund import bilder, laden  # noqa: E402

WURZEL = Path(__file__).resolve().parent.parent
SPIEL = WURZEL / "game"
ZIEL = SPIEL / "daten" / "mund"
RATE = 16000
SCHRITT_MS = 60
# Anteil der lauten Stellen (90. Perzentil der Fenster mit Ton), ab dem halb bzw. offen gilt
HALB = 0.18
OFFEN = 0.55
STILLE = 0.02  # absolut (Vollaussteuerung = 1): darunter ist es Pause, egal wie leise die Aufnahme ist


def pegel(datei: Path) -> np.ndarray:
    roh = subprocess.run(
        ["ffmpeg", "-v", "error", "-i", str(datei), "-ac", "1", "-ar", str(RATE), "-f", "s16le", "-"],
        capture_output=True, check=True).stdout
    ton = np.frombuffer(roh, dtype=np.int16).astype(np.float32) / 32768.0
    n = RATE * SCHRITT_MS // 1000
    schritte = max(1, int(np.ceil(len(ton) / n)))
    ton = np.pad(ton, (0, schritte * n - len(ton)))
    return np.sqrt((ton.reshape(schritte, n) ** 2).mean(axis=1))


def kurve(rms: np.ndarray) -> str:
    laut = rms[rms > STILLE]
    if laut.size == 0:
        return "0" * len(rms)
    oben = float(np.percentile(laut, 90))
    stufe = np.where(rms < max(STILLE, HALB * oben), 0, np.where(rms < OFFEN * oben, 1, 2))
    # Einzelne Lücken schließen (x 0 x → x 1 x), einzelne Ausreißer nach offen dämpfen
    for i in range(1, len(stufe) - 1):
        if stufe[i] == 0 and stufe[i - 1] > 0 and stufe[i + 1] > 0:
            stufe[i] = 1
    return "".join(str(int(s)) for s in stufe)


def kurven(sprache: str) -> dict:
    dateien = sorted((SPIEL / "audio" / "stimmen" / sprache).glob("*.ogg"))
    with ThreadPoolExecutor() as pool:
        werte = list(pool.map(lambda d: kurve(pegel(d)), dateien))
    return {d.stem: w for d, w in zip(dateien, werte)}


def figuren() -> dict:
    out = {}
    for datei in sorted((SPIEL / "daten" / "figuren").glob("*.json")):
        fid = datei.stem
        d = json.loads(datei.read_text(encoding="utf-8"))
        t = d["animationen"].get("talk")
        if not t or "idle" not in d["animationen"]:
            continue
        von = int(t["von"])
        # Gruppen (Flamingos) haben je Sprecher einen eigenen Block aus sechs Bildern; sie reden reihum.
        sprecher = range(int(t["bilder"]) // len(ZELLEN))
        if t.get("folge") == [b + k * len(ZELLEN) for k in sprecher for b in FOLGE]:
            stufen = []
            for k in sprecher:
                lagen = {}
                for j, (ruhe, stufe) in enumerate(ZELLEN):
                    lagen.setdefault(ruhe, {})[stufe] = von + k * len(ZELLEN) + j
                stufen += [[lagen[r][s] for s in ("zu", "halb", "offen")] for r in sorted(lagen)]
            out[fid] = {"stufen": stufen}
            continue
        _, zellen = laden(fid)
        ruhe = bilder(d, zellen, "idle")[0].astype(int)
        abstand = [int((np.abs(b.astype(int) - ruhe).sum(axis=2) > 0).sum()) for b in bilder(d, zellen, "talk")]
        out[fid] = {"zu": von + int(np.argmin(abstand))}
    return out


def schreiben(pfad: Path, daten: dict) -> None:
    pfad.parent.mkdir(parents=True, exist_ok=True)
    pfad.write_text(json.dumps(daten, ensure_ascii=False, separators=(",", ":"), sort_keys=True) + "\n",
                    encoding="utf-8")


def main() -> int:
    sprache = sys.argv[sys.argv.index("--sprache") + 1] if "--sprache" in sys.argv else "de"
    pfad = ZIEL / f"{sprache}.json"
    if "--pruefen" in sys.argv:
        stimmen = {d.stem for d in (SPIEL / "audio" / "stimmen" / sprache).glob("*.ogg")}
        vorhanden = set(json.loads(pfad.read_text(encoding="utf-8"))["kurven"]) if pfad.exists() else set()
        ohne, alt = sorted(stimmen - vorhanden), sorted(vorhanden - stimmen)
        if ohne or alt:
            print(f"mund_kurve: {len(ohne)} Aufnahmen ohne Kurve, {len(alt)} Kurven ohne Aufnahme "
                  f"(python3 tools/mund_kurve.py --sprache {sprache}); z. B. {(ohne + alt)[:3]}")
            return 1
        return 0
    schreiben(pfad, {"schritt_ms": SCHRITT_MS, "kurven": kurven(sprache)})
    schreiben(ZIEL / "figuren.json", figuren())
    print(f"geschrieben: {pfad.relative_to(WURZEL)}, game/daten/mund/figuren.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
