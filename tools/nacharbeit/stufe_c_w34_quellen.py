"""Quellen für Stufe C Welt 3, Welt 4 und Finale aus den Gemini-Rohbildern vom 19.12.2026 (Aufträge A1–A18, B1–B21,
Prompts in auftraege.md auf dem Austauschzweig claude/welt34f-gemini-austausch). Rechnet jede Pose mit
gemini_einpassen.py auf die Zelle der genannten Bewegung zurück und legt sie als
tools/nacharbeit/quellen/stufe_c/<name>.png ab; eingesetzt wird in stufe_c_welt3/_welt4/_finale/_welt1.py.

    CQ_GEMINI_ROH=<Ordner mit welt-1, welt-3, welt-4, finale> python3 tools/nacharbeit/stufe_c_w34_quellen.py [name …]

Am PC liegen die Rohbilder unter assets/max/generiert/gemini/<welt>/stufe-c-2026-12-19/.
Die Quellen werden gegen den aktuellen Spielstand der Figur eingepasst, deshalb vor einem erneuten Lauf
stufe_c.py nicht zwischendurch mit anderen Bögen laufen lassen.
"""
import os
import sys
from pathlib import Path

import numpy as np
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gemini_einpassen as G  # noqa: E402

ROH = Path(os.environ.get("CQ_GEMINI_ROH", "/tmp/roh/austausch-2026-12-19/roh"))

# name: (rohbild, figur, bewegung, bild, {pose, band, spiegeln, streng, masstab, zusatz, ref})
# kerne: x-Lage der Köpfe (im ggf. gespiegelten Rohbild); Posen wachsen davon aus statt gerader Spalten
# teile: N Posen berühren sich, Bogen in N gleich breite Spalten teilen
# linien: [(roh_rgb, toleranz, ziel_rgb)] dünne Teile (gemini_einpassen.einpassen)
# fuss_links: (x, y) linke Kante der untersten 8 Zeilen (Hinterteil eines Tiers) und Unterkante dorthin
# breite: Zelle wird beim Einbau auf diese Breite verbreitert (breiter() in stufe_c_welt3.py)
# fuss_rechts: (x, y) rechte Fußkante und Sohle nach dem Einpassen dorthin schieben
# ref: Bezugszelle (bewegung, bild) für Maßstab und Lage, Standard die Zielzelle selbst
LOEFFEL = ("966446", "c3875a", "6e4632")  # Holzlöffel (A18), nicht in Moderworts Palette
AUFTRAEGE = {
    "1245_reden_finger": ("welt-4/A2_kommissar_bogen_1", "kommissar", "reden_finger", 1, {"pose": 1, "ref": ("idle", 0)}),
    "1245_seufzen": ("welt-4/A2_kommissar_bogen_1", "kommissar", "seufzen", 1, {"pose": 2, "ref": ("idle", 0)}),
    "1248_taste_halten": ("welt-4/A2_kommissar_bogen_1", "kommissar", "taste_geben", 1, {"pose": 3, "ref": ("idle", 0)}),
    "1248_taste_leer": ("welt-4/A2_kommissar_bogen_1", "kommissar", "taste_geben", 2, {"pose": 4, "ref": ("idle", 0)}),
    "1310_halb_auf": ("welt-4/A3_zappmann_bogen_2", "zappmann", "halb_aufstehen", 2,
                      {"pose": 2, "masstab": 0.1215, "fuss_rechts": (125, 210)}),
    "1310_hinsetzen": ("welt-4/A3_zappmann_bogen_2", "zappmann", "halb_aufstehen", 3,
                        {"pose": 3, "masstab": 0.1215, "fuss_rechts": (125, 210)}),
    "1306_einholen": ("welt-4/A4_wonder_wilma_werfen_bogen_2", "wonder_wilma", "seil_werfen", 2,
                      {"pose": 2, "streng": True, "ref": ("idle", 0),
                       "linien": [((245, 240, 150), 40, (251, 236, 171))]}),
    "1144_leere_hand_schild": ("welt-3/A5_morphaeus_leere_hand_2_schild", "morphaeus", "leere_hand", 2, {}),
    "1143_nicken_3": ("welt-3/A5_morphaeus_nicken_3", "morphaeus", "nicken", 3, {}),
    "1139_stirn": ("welt-3/A6_orakel_oma_blech_bogen_1", "orakel_oma", "idle", 0, {"pose": 2, "teile": 4}),
    "1136_lachen_brille": ("welt-3/A7_kalle_lachen_2_brille_v2", "kalle", "lachen", 2, {}),
    "1356_kuchen": ("finale/A13_oma_kuchen_schneiden_1", "oma", "kuchen_schneiden", 1, {}),
    "1383_keks": ("finale/A13_oma_keks_beissen_1", "oma", "keks_beissen", 1, {}),
    "1384_gabel": ("finale/A13_oma_gabel_1_v2", "oma", "gabel", 1, {}),
    "1385_decke": ("finale/A14_zeldina_finale_decke_ansehen_1", "zeldina_finale", "decke_ansehen", 1, {}),
    "1386_teller": ("finale/A14_zeldina_finale_kuchenteller_1", "zeldina_finale", "kuchenteller", 1, {}),
    "1387_abstauben": ("finale/A14_zeldina_finale_abstauben_1", "zeldina_finale", "abstauben", 1, {}),
    "1239_hinlegen_1": ("welt-4/A8_gepard_hinlegen_bogen_1", "gepard", "hinlegen", 1,
                        {"pose": 1, "teile": 3, "ref": ("idle", 0)}),
    "1239_hinlegen_2": ("welt-4/A8_gepard_hinlegen_bogen_1", "gepard", "hinlegen", 3,
                        {"pose": 2, "teile": 3}),
    "1299_landung": ("welt-4/A9_sitcom_vater_bogen_1", "sitcom_vater", "aufspringen", 4, {"pose": 1, "ref": ("aufspringen", 1)}),
    "1300_umklammern": ("welt-4/A9_sitcom_vater_bogen_1", "sitcom_vater", "dose_umklammern", 1, {"pose": 2, "ref": ("idle", 0)}),
    "1300_streicheln": ("welt-4/A9_sitcom_vater_bogen_1", "sitcom_vater", "dose_streicheln", 1, {"pose": 3, "ref": ("idle", 0)}),
    "1312_ins_grab_3": ("welt-4/A10_zombie_ins_grab_3_v2", "zombie", "ins_grab", 3, {}),
    "1232_geraet_brust": ("welt-4/A12_fbi_agent_bogen_1", "fbi_agent", "geraet", 1, {"pose": 1, "ref": ("idle", 0), "breite": 150}),
    "1232_geraet_reichen": ("welt-4/A12_fbi_agent_bogen_1", "fbi_agent", "geraet", 2, {"pose": 2, "ref": ("idle", 0), "breite": 150}),
    "1117_schritt": ("welt-3/A16_deckert_bogen_1", "deckert", "seitschritt", 1,
                     {"pose": 1, "ref": ("idle", 0), "breite": 150, "fuss_links": (48, 208)}),
    "1142_stift_tief": ("welt-3/A16_deckert_bogen_1", "deckert", "rede_geste", 1, {"pose": 2, "ref": ("idle", 0)}),
    "1142_stift_hoch": ("welt-3/A16_deckert_bogen_1", "deckert", "rede_geste", 2, {"pose": 3, "ref": ("idle", 0)}),
    "1141_schreiben_1": ("welt-3/A16_deckert_bogen_2", "deckert", "notieren", 4, {"pose": 3, "ref": ("idle", 0)}),
    "1140_schwein_1": ("welt-3/A17_orakel_oma_sparschwein_bogen_1", "orakel_oma", "sparschwein", 0,
                         {"pose": 1, "teile": 4, "ref": ("idle", 0)}),
    "1140_schwein_2": ("welt-3/A17_orakel_oma_sparschwein_bogen_1", "orakel_oma", "sparschwein", 0,
                         {"pose": 2, "teile": 4, "ref": ("idle", 0)}),
    "1140_schwein_3": ("welt-3/A17_orakel_oma_sparschwein_bogen_1", "orakel_oma", "sparschwein", 0,
                         {"pose": 3, "teile": 4, "ref": ("idle", 0)}),
    "1140_schwein_4": ("welt-3/A17_orakel_oma_sparschwein_bogen_1", "orakel_oma", "sparschwein", 0,
                         {"pose": 4, "teile": 4, "ref": ("idle", 0)}),
    "a18_mod_ohne": ("welt-1/A18_moderwort_bogen_1", "moderwort", "idle", 0, {"pose": 1, "teile": 3}),
    "a18_mod_loeffel": ("welt-1/A18_moderwort_bogen_1", "moderwort", "idle", 0,
                        {"pose": 2, "teile": 3, "zusatz": LOEFFEL}),
    "a18_mod_zaubern": ("welt-1/A18_moderwort_bogen_1", "moderwort", "zaubern", 2,
                        {"pose": 3, "teile": 3, "ref": ("idle", 0), "zusatz": LOEFFEL}),
    "a18_zel_stab": ("welt-1/A18_zeldina_stab_bogen_1", "zeldina", "idle", 0, {"pose": 1}),
    # Priorität B (19.12.)
    "b1108_watscheln_2": ("welt-3/B1_max_ente_watscheln_2", "max_ente", "watscheln", 2, {}),
    "b1130_schale_2": ("welt-3/B3_herr_vier_schale_hinstellen_2", "herr_vier", "schale_hinstellen", 2, {}),
    "b1150_flehen_1": ("welt-3/B4_opa_hologramm_flehen_1", "opa_hologramm", "flehen", 1, {}),
    "b1151_drucken_3": ("welt-3/B5_piepsi_drucken_3", "piepsi", "drucken", 3, {}),
    "b1190_laken_1": ("welt-4/B8_fledermann_laken_werfen_1", "fledermann_kopfueber", "laken_werfen", 1, {}),
    "b1226_flucht_1": ("welt-4/B10_dr_werbepause_gestank_flucht_1", "dr_werbepause", "gestank_flucht", 1, {}),
    "b1304_buntstift_2": ("welt-4/B14_wettkandidat_buntstift_2", "wettkandidat", "buntstift", 2, {}),
    "b1370_arm_1": ("finale/B16_modell_0815_arm_drehen_1", "modell_0815", "arm_drehen", 1, {}),
    "b1132_keks_2": ("welt-3/B18_herr_vier_glueckskeks_2", "herr_vier", "glueckskeks", 2, {}),
    "b1135_kabel_4": ("welt-3/B19_kalle_kabel_4", "kalle", "kabel", 4, {}),
    "b1161_geste_1": ("welt-3/B7_schmidt_ohne_brille_geste_bogen_1", "schmidt_ohne_brille", "reden_pose", 0, {"pose": 1, "teile": 3, "ref": ("idle", 0)}),
    "b1161_geste_2": ("welt-3/B7_schmidt_ohne_brille_geste_bogen_1", "schmidt_ohne_brille", "reden_pose", 0, {"pose": 2, "teile": 3, "ref": ("idle", 0)}),
    "b1200_sprung": ("welt-4/B9_loewe_sprung_krone_bogen_1", "loewe", "sprung_krone", 1, {"pose": 1, "teile": 2}),
    "b1200_landung": ("welt-4/B9_loewe_sprung_krone_bogen_1", "loewe", "sprung_krone", 4, {"pose": 2, "teile": 2, "masstab": 0.1449}),
    "b1307_zapp_3": ("welt-4/B15_zappmann_bogen_1", "zappmann", "arme_ausbreiten", 0, {"pose": 3, "teile": 3, "ref": ("idle", 0)}),
    "1141_schreiben_2": ("welt-3/A16_deckert_bogen_2", "deckert", "notieren", 4, {"pose": 4, "ref": ("idle", 0)}),
}
# Runde 6 (Sebastian 19.12. 15:12, Rohbilder roh2/ auf dem Austauschzweig, CQ_GEMINI_ROH=…/roh2)
AUFTRAEGE.update({
    **{f"c11_ofentuer_{k}": ("welt-3/C11_hausmeister_ofentuer_bogen_1", "hausmeister", "ofentuer_halten", 0,
                             {"pose": k + 1, "teile": 3}) for k in (0, 1, 2)},
    **{f"c1_vier_{k}": ("welt-3/C1_herr_vier_loeffel_bogen_1", "herr_vier", "idle", 0,
                        {"pose": k, "teile": 4}) for k in (1, 2)},
    **{f"c2_kabel_{k}": ("welt-3/C2_kalle_kabel_bogen_1", "kalle", "kabel", 1,
                         {"pose": k, "teile": 2, "ref": ("kabel", 2)}) for k in (1, 2)},
    "c3_nicken_halb": ("welt-3/C3_morphaeus_nicken_halb", "morphaeus", "nicken", 0, {}),
    **{f"c4_flehen_{k}": ("welt-4/C4_opa_hologramm_flehen_bogen_1", "opa_hologramm", "flehen", 1,
                          {"pose": k, "teile": 2, "ref": ("flehen", 1)}) for k in (2,)},
    "c5_geier_2": ("welt-4/C5_geier_eincremen_bogen_1", "geier", "eincremen", 1,
                   {"pose": 2, "teile": 2, "ref": ("idle", 0)}),
    **{f"c6_laken_{k}": ("welt-4/C6_fledermann_laken_werfen_bogen_1", "fledermann_kopfueber", "laken_werfen", 0,
                         {"pose": k, "teile": 2, "ref": ("laken_werfen", 0)}) for k in (1, 2)},
    "c7_kuchen_greifen": ("finale/C7_zeldina_finale_kuchenteller_greifen", "zeldina_finale", "kuchenteller", 0,
                          {"ref": ("idle", 0)}),
    **{f"c9_brille_{k}": ("welt-3/C9_schmidt_brille_ab_bogen_1", "schmidt", "brille_ab", 1,
                          {"pose": k, "teile": 4, "ref": ("idle", 0), "masstab": 0.19}) for k in (1, 2, 3, 4)},
})

# Runde 7 (Sebastian 19.12. 16:20/16:24, Rohbilder roh3/ auf dem Austauschzweig, am PC stufe-c-2026-12-19c/)
AUFTRAEGE.update({
    **{f"r7_zeldina_{k}": ("finale/R3_zeldina_abstauben", "zeldina_finale", "abstauben", 1,
                           {"pose": k, "teile": 3, "ref": ("idle", 0)}) for k in (1, 3)},
    "r7_mutti": ("welt-3/R5_mutti_beleidigt", "mutti", "beleidigt", 1, {"ref": ("idle", 0)}),
})

# Runde 8 (Sebastian 19.12. 17:48, Rohbilder roh4/ auf dem Austauschzweig, am PC stufe-c-2026-12-19d/)
# Die Läufer berühren sich mit Beinen und Schild: Posen wachsen von den Köpfen aus. R8 schaut schon wie der Stand
# nach links, also NICHT spiegeln (gespiegelt rannte er im Spiel rückwärts, Sebastian 19.12. 18:39).
NOTIZBUCH = ("f4ecd4", "d8ccae", "583020", "3e2216")  # Seite, Seitenschatten, Einband, Einbandschatten
KOEPFE_R8 = {"B": (432, 1032, 1712, 2352)}  # R8A (Schild hoch, steife Beine) nicht verwendet
AUFTRAEGE.update({
    **{f"r8_rennen_{b.lower()}{k}": (f"welt-4/R8{b}_dr_werbepause_rennen", "dr_werbepause", "rennen", 0,
                                     {"pose": k, "kerne": KOEPFE_R8[b], "ref": ("idle", 0),
                                      "masstab": 0.152})
       for b in "B" for k in (1, 2, 3, 4)},
    # Runde 10: R9 hatte drei Arme; R10 (ein Bild, schaut nach rechts) gespiegelt auf die Blickrichtung des Stands
    "r10_flucht": ("welt-4/R10_dr_werbepause_flucht", "dr_werbepause", "gestank_flucht", 1,
                   {"ref": ("idle", 0), "spiegeln": True}),
    # Seite cremeweiß und Einband rotbraun als eigene Farben, sonst wird die Seite hautfarben (Sebastian 18:39)
    # Runde 12 (Sebastian 22:28, Karte „Ja, 6 Posen für 0,42 $“): Griff in die Tasche, Buch heraus, Buch vor der Brust,
    # offen, zweimal schreiben; jedes Bild aus dem Stand (5 Hände vertauscht, 6 Buch tiefer: verworfen)
    **{f"r12_kommissar_{k}": (f"welt-4/K12_kommissar_{k}", "kommissar", "idle", 0,
                              {"ref": ("idle", 0), "zusatz": NOTIZBUCH}) for k in (1, 2, 3, 4)},
})


def erzeugen(name):
    roh, fid, an, i, opt = AUFTRAEGE[name]
    ref = G.zelle(fid, *opt["ref"]) if "ref" in opt else G.zelle(fid, an, i)
    if "breite" in opt:
        # Zelle wird beim Einbau mit breiter() mittig verbreitert
        pad = (opt["breite"] - ref.shape[1]) // 2
        ref = np.pad(ref, ((0, 0), (pad, opt["breite"] - ref.shape[1] - pad), (0, 0)))
    pal = G.figur_palette(fid)
    if opt.get("zusatz"):
        pal = np.concatenate([pal, [[int(h[k:k + 2], 16) for k in (0, 2, 4)] for h in opt["zusatz"]]])
    z, s, iou = G.einpassen(ROH / f"{roh}.png", ref, pal.astype(np.uint8), opt.get("pose", 1), opt.get("band"),
                            opt.get("masstab"), opt.get("spiegeln", False), opt.get("streng", False),
                            linien=opt.get("linien", ()), teile=opt.get("teile"), kerne=opt.get("kerne"))
    if "fuss_rechts" in opt:
        # rechte Kante des Fußes (unterste 6 Zeilen) und Sohle auf festen Punkt (Fuß bleibt am Boden stehen)
        xr, unten = opt["fuss_rechts"]
        m = z[..., 3] > 0
        u = np.nonzero(m.any(1))[0].max()
        r = np.nonzero(m[u - 5:u + 1].any(0))[0].max()
        z = np.roll(np.roll(z, unten - u, 0), xr - r, 1)
    if "fuss_links" in opt:
        xl, unten = opt["fuss_links"]
        m = z[..., 3] > 0
        u = np.nonzero(m.any(1))[0].max()
        lx = np.nonzero(m[u - 7:u + 1].any(0))[0].min()
        z = np.roll(np.roll(z, unten - u, 0), xl - lx, 1)
    G.ZIEL.mkdir(parents=True, exist_ok=True)
    Image.fromarray(z).save(G.ZIEL / f"{name}.png")
    print(f"{name}: Maßstab {s:.4f}, IoU {iou:.3f}")


if __name__ == "__main__":
    for n in sys.argv[1:] or AUFTRAEGE:
        erzeugen(n)
