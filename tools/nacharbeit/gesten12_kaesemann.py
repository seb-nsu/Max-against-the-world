"""Paket P12: die geänderten Max-Gesten ins Käsemann-Blatt übertragen (Fable-Review R6-PR-403, 24.12.2026).

kaesemann.py baut max_kaesemann aus dem ganzen max.png neu und würde dabei Handarbeit an anderen Bewegungen
(Gang, Aufheben, Hinknien …) überschreiben. Hier bekommen nur die Gesten aus P12 die Auflage aus kaesemann.py
(Umhang hinter dem Rücken, Käsemaske übers Auge) und ersetzen ihre alte Fassung im Käsemann-Blatt; Folge und
Tempo kommen aus max.json. Alle anderen Bewegungen bleiben pixelgleich.
Aufruf (nach gesten12_pixellab.py und gesten12_baukasten.py): python3 tools/nacharbeit/gesten12_kaesemann.py
Danach: python3 tools/alles_pruefen.py --erzeugen (kaesemann_pruefen.py prüft den Sitz der Maske)
"""
import sys
from pathlib import Path

import numpy as np

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "nacharbeit"))
sys.path.insert(0, str(R / "tools" / "grafik_w4"))
import gesten12_pixellab as g12  # noqa: E402  (Bogen aus dem Arbeitsstand)
import kaesemann as K  # noqa: E402
import stufe_c as sc  # noqa: E402

GESTEN = ["lichtroehre_heben", "mit_drachenei", "mit_energiezelle", "mit_kornsack", "nudeln", "pastille",
          "regen_wischen", "ruecken_halten", "schlucken", "stempel_ansehen"]


AUS_DEM_STAND = {"lichtroehre_heben", "mit_drachenei", "mit_energiezelle", "pastille", "regen_wischen",
                 "ruecken_halten", "schlucken", "stempel_ansehen"}   # Kopf = Stand-Kopf (gesten12_baukasten.py)


VOR_DEM_GESICHT = {"regen_wischen"}   # Ärmel und Hand vor dem Gesicht, Kopf ohne Neigung: Maske hinter den Arm


def kostuem(name, i, c, stand_auge, idle):
    """Umhang und Maske. Bei den Baukasten-Gesten ist der Kopf der Stand-Kopf, also gilt das Stand-Auge (die Suche
    rutscht bei zugekniffenen Augen oder dem Ärmel vor dem Gesicht auf die Nase). Nur schlucken neigt den Kopf:
    dort gilt die Suche, solange sie höchstens 3 px neben dem Stand-Auge liegt."""
    b = c.copy()
    K.umhang(b, 0)
    fest = K.AUGE_FEST.get((name, i))
    if fest is None and name in AUS_DEM_STAND:
        probe = c.copy()
        auge = K.maske(probe, c)
        if (name != "schlucken" or auge is None
                or abs(auge[0] - stand_auge[0]) + abs(auge[1] - stand_auge[1]) > 3):
            fest = stand_auge
    K.maske(b, c, fest)
    if name in VOR_DEM_GESICHT:
        arm = np.any(c != idle, axis=-1) & (c[..., 3] > 0)
        b[arm] = c[arm]
    return b


def main():
    m, k = g12.Bogen("max"), g12.Bogen("max_kaesemann")
    idle = m.get("idle", 0)
    stand_auge = K.maske(idle.copy(), idle)
    for an in GESTEN:
        quelle = m.anim(an)
        bilder = [kostuem(an, i, m.get(an, i), stand_auge, idle) for i in range(quelle["bilder"])]
        a = k.anim(an)
        for i in range(a["bilder"]):
            k.put(an, i, np.zeros((k.H, k.W, 4), k.im.dtype))
        a["bilder"] = 0
        sc.anhaengen(k, an, bilder)
        for schl in ("folge", "ms", "schleife"):
            if schl in quelle:
                a[schl] = quelle[schl]
            else:
                a.pop(schl, None)
        print(f"max_kaesemann {an}: {len(bilder)} Bilder")
    k.speichern()


if __name__ == "__main__":
    main()
