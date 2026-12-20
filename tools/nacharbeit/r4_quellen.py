"""Runde-4-Reste (1125, 1126, 1157, 1229, 1231, 1296, 1308, 1309) und Zappmann aufstehen (D5, zweiter Lauf):
Sebastians Gemini-Chat-GIFs vom 20.12.2026 (Projektordner runde4-gif-vorlagen-2026-12-20/gifs/) auf die
Zellgröße bringen. Wo die Bewegung über die Zelle hinausragt (Schirm über dem Kopf, Bein nach hinten), wird die
Zelle oben bzw. links und rechts gleich weit erweitert; stufe_c_finale.py erweitert den Bogen um dieselben Werte.

    python3 tools/nacharbeit/r4_quellen.py [<gif-ordner> [<name> ...]]

Ergebnis: tools/nacharbeit/quellen/stufe_c/r4_<name>.png (alle GIF-Bilder als Streifen).
"""
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import gif_einpassen as gif  # noqa: E402
import gemini_einpassen as ge  # noqa: E402

# name: (gif, figur, Bezugszelle, GIF-Bild wie der Bezug, oben, seitlich je Seite, Vorbehandlung)
# Vorbehandlung: "sofa" = grünes Platzhalter-Sofa wird Hintergrund, "dampf" = rosa Dampf über dem Nudelkarton weg
# (der Stand hat keinen; in der Palette der Figur würde er zu lila Haarfarbe)
AUFTRAEGE = {
    "frau": ("bc484bda", "frau_regenschirm", ("idle", 0), 0, 22, 0, ""),
    "rebellin": ("a1ee4631", "rebellin", ("idle", 0), 0, 0, 12, ""),    # Lauf mit Essen 20.12. 12:08
    "erzaehler": ("bc8b5d22", "erzaehler", ("idle", 0), 0, 4, 0, ""),
    "fabrikarbeiter": ("25a4d575", "fabrikarbeiter", ("hebel", 1), 0, 0, 16, ""),
    "sicherheitsmann": ("9def482b", "sicherheitsmann", ("idle", 0), 0, 0, 6, ""),
    "hausmeister": ("36df93f2", "hausmeister", ("idle", 0), 0, 0, 0, ""),
    "zappmann_sofa": ("74b4daf0", "zappmann", ("idle", 0), 7, 0, 6, "sofa"),
    "zappmann_starren": ("9570e1da", "zappmann", ("starren", 1), 0, 0, 6, ""),
    "hyaene": ("2beb97f7", "hyaene", ("walk", 7), 0, 0, 0, ""),        # 1243 Gang, Gemini-Chat 20.12. 12:33
    "schmidt": ("ea954d8d", "schmidt", ("idle", 0), 0, 0, 0, ""),       # 1121 Gang, Gemini-Chat 20.12. 12:40
    "zappmann_aufstehen": ("c7b5f469", "zappmann", ("idle", 0), 29, 0, 6, ""),
}

# Zusatzfarben, die der Stand nicht hat (sonst landen Nudeln als Haut-Grau und Haar-Lila im Gesicht)
NUDELN = ((236, 208, 140), (212, 172, 92), (172, 132, 62))
ZUSATZ = {"rebellin": NUDELN}


def erweitert(ref, oben, seite):
    h, w = ref.shape[:2]
    r = np.zeros((h + oben, w + 2 * seite, 4), np.uint8)
    r[oben:, seite:seite + w] = ref
    return r


def main():
    ordner = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/mnt/project-files/runde4-gif-vorlagen-2026-12-20/gifs")
    nur = sys.argv[2:] or list(AUFTRAEGE)
    for name in nur:
        g, fid, bezug, bb, oben, seite, vor = AUFTRAEGE[name]
        roh = [np.array(f) for f in gif.bilder(ordner / f"{g}.gif")]
        for f in roh:
            a = f.astype(int)
            if vor == "sofa":
                f[(a[..., 1] > 140) & (a[..., 0] < 120) & (a[..., 2] < 120)] = (255, 0, 255)
            if vor == "dampf":
                f[(a[..., 0] > 200) & (a[..., 2] > 190) & (a[..., 1] > 45) & (a[..., 1] < 190)] = (255, 0, 255)
        ref = erweitert(ge.zelle(fid, *bezug), oben, seite)
        print(name, end=": ")
        pal = ge.figur_palette(fid)
        if name in ZUSATZ:
            pal = np.concatenate([np.asarray(pal), np.asarray(ZUSATZ[name], dtype=np.asarray(pal).dtype)])
        z = gif.umrechnen(roh, ref, pal, bb)
        Image.fromarray(np.concatenate(z, 1)).save(ge.ZIEL / f"r4_{name}.png")


if __name__ == "__main__":
    main()
