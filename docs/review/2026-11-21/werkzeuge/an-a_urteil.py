#!/usr/bin/env python3
"""an-a: Urteil je Animation (läuft rund / brauchbar / schwach) und Schwäche in Stichworten.

Liest belege/an-a/bestand.csv, messwerte.csv, reden.csv und ambiente.csv, schreibt
  belege/an-a/bestand.csv          (ergänzt um urteil, schwaeche, urteil_aus)
  belege/an-a/ambiente.csv         (ergänzt um urteil, schwaeche)
  belege/an-a/urteile_zaehlung.md  (Zählung je Art und je Abschnitt, Liste der schwachen)

Das Urteil entsteht in zwei Stufen:
1. Regel aus den Messwerten (unten, `regel()`): Bildzahl, Schrittgleichmaß (ruck = größter/mittlerer
   Schritt), Schleifennaht, Größe und Fußlinie gegen den Stand, Farbe gegen den Stand, Art des Redens
   (Mund am Stand oder Wechsel ganzer Posen).
2. Sichtprüfung am Kontaktbogen (`SICHT`): überschreibt die Regel, wo das Bild etwas anderes zeigt.
`urteil_aus` sagt, woher das Urteil stammt ("Regel" oder "Sicht").

Reihenfolge: erst an-a_bestand.py, an-a_messen.py, an-a_ambiente.py, dann dieses Skript.
"""
import csv
import importlib.util
from collections import Counter, defaultdict
from pathlib import Path

_spec = importlib.util.spec_from_file_location("ana", Path(__file__).with_name("an-a_gemeinsam.py"))
ana = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ana)
ZIEL = ana.ZIEL

RUND, BRAUCHBAR, SCHWACH, ENTFAELLT = "läuft rund", "brauchbar", "schwach", "entfällt"

# Gang gegen Tempo: Figur -> (Animation, Tempo im Code px/s, Schätzung "Tempo ohne Rutschen" px/s von..bis).
# Schätzung aus der Schrittweite am Bogen mit zwei Verfahren (Standfuß-Verfolgung, Spreizweite); grob.
GANG_TEMPO = {
    "max": ("walk", "150", "106–181"), "opa": ("walk", "55", "6–42"), "pixel": ("walk", "110 (Taverne 60)", "92"),
    "humbert": ("walk", "60", "102–217"), "waldemar": ("walk", "90", "100–319"),
    "rotkaeppchen": ("walk", "90/110", "146–221"), "xxl_ziege": ("gehen", "90", "148–220"),
    "faehrmann": ("walk", "45", "64–137"), "minka": ("walk", "80/110", "35–43"),
    "schwarze_katze": ("walk", "55", "33–43"), "hofkater": ("weggehen", "55", "54–58"),
    "hermes": ("joggen", "125", "115–145"), "klon": ("walk", "72", "68–108"),
    "morphaeus": ("walk", "80", "91–95"), "archimedes_handtuch": ("heureka", "170", "100–186"),
}
TEMPO_PASST_NICHT = {"humbert", "waldemar", "rotkaeppchen", "xxl_ziege", "faehrmann", "minka"}

# Sichtprüfung: (Figur, Animation) -> (Urteil, Schwäche). Ersetzt die Regel.
SICHT = {
    # Max
    ("max", "idle"): (RUND, "ein Schritt (Blinzeln) 4,8-mal so groß wie die Atembilder, gewollt"),
    ("max", "walk"): (RUND, ""), ("max", "barfuss"): (RUND, ""), ("max", "treppe_walk"): (RUND, ""),
    ("max", "hexenschuss_gehen"): (RUND, ""),
    ("max", "gehen_vorn"): (BRAUCHBAR, "Beine bewegen sich kaum; eigene Zeichnung (Farbe ΔRGB 16 zum Stand)"),
    ("max", "gehen_hinten"): (BRAUCHBAR, "Schleifennaht 4,3-fach über dem mittleren Schritt (alt A-05: 3,6)"),
    ("max", "benutzen"): (BRAUCHBAR, "größter Schritt 2,7-fach"),
    ("max", "wackeln"): (BRAUCHBAR, "größter Schritt 4,8-fach"),
    ("max", "speer"): (BRAUCHBAR, "größter Schritt 3,8-fach (Wurf)"),
    ("max", "diskus"): (SCHWACH, "vom Stand in die Hocke ohne Zwischenbild: Schritt Bild 1→2 ist 5,9-fach; zweiter Sprung Hocke → Ausfallschritt"),
    ("max", "hinsetzen"): (SCHWACH, "Bild 0→1: Zeichnung wechselt zur Dreiviertel-Ansicht, Kiste taucht auf (Schritt 3,2-fach); laut Skript sitzt er auf dem Hebel"),
    ("max", "bohne"): (BRAUCHBAR, "eigene Zeichnung (Dreiviertel-Ansicht), Einstieg nicht aus dem Stand"),
    ("max", "fallen"): (BRAUCHBAR, "eigene Zeichnung, Einstieg nicht aus dem Stand"),
    ("max", "melken"): (BRAUCHBAR, "eigene Zeichnung mit gemalter Ziege, 26 % kleiner als der Stand, Einstieg nicht aus dem Stand"),
    ("max", "katapult"): (BRAUCHBAR, "Bilder 4–13 fast gleiche Flugpose, 6 px über der Fußlinie (gewollt), größter Schritt 3,2-fach"),
    ("max", "heisser_sand"): (BRAUCHBAR, "Hüpfen 6 px (gewollt), größter Schritt 2,3-fach"),
    ("max", "schulterzucken"): (BRAUCHBAR, "Bild 3 weicht in der Zeichnung ab"),
    ("max", "kochloeffel"): (RUND, "Einstieg nicht aus dem Stand"),
    ("max", "zeitlupe"): (RUND, ""), ("max", "vom_sofa_aufstehen"): (RUND, ""), ("max", "vom_boden_aufstehen"): (RUND, ""),
    ("max", "kapsel_aufstehen"): (BRAUCHBAR, "alte Kapsel mitgemalt (93 % neue Farben); ungenutzt"),
    ("max", "kapsel_hinlegen"): (BRAUCHBAR, "alte Kapsel mitgemalt; ungenutzt"),
    # Pixel
    ("pixel", "idle"): (BRAUCHBAR, "Standbild: 5 von 6 Bildern gleich, im sechsten 2 Pixel anders"),
    ("pixel", "talk"): (SCHWACH, "andere Zeichnung als der Stand (91,6 % der Fläche ändern sich, Einstieg 66,7); Schleifennaht 2,0-fach"),
    ("pixel", "walk"): (BRAUCHBAR, "8 × 30 ms = 0,24 s je Folge, kurze Beine; Farbe ΔRGB 16 zum Stand"),
    ("pixel", "gehen_hinten"): (BRAUCHBAR, "Schleifennaht 2,3-fach; Fußlinie −2 px"),
    ("pixel", "aufstehen"): (SCHWACH, "sieben verschieden große Zeichnungen, Höhe schwankt 42,6 %"),
    ("pixel", "hinlegen"): (SCHWACH, "verschieden große Zeichnungen, Höhe schwankt 41,0 %"),
    ("pixel", "aufwachen"): (SCHWACH, "3 Bilder, eingerollt → stehend ohne Zwischenpose (pr-p, Kandidaten)"),
    ("pixel", "springen"): (SCHWACH, "Flugbahn springt (pr-p, Kandidaten)"),
    ("pixel", "schnuppern"): (SCHWACH, "sitzt → steht → sitzt in 4 Bildern ohne Zwischenpose, Höhe springt 26,2 %"),
    ("pixel", "putzen"): (BRAUCHBAR, "andere Zeichnung als der Stand (23 % höher)"),
    ("pixel", "fauchen"): (BRAUCHBAR, "andere Zeichnung als der Stand"),
    ("pixel", "haare"): (BRAUCHBAR, "größter Schritt 4,2-fach; Haare mitgemalt"),
    ("pixel", "minka_umgarnen"): (BRAUCHBAR, "Minka mitgemalt"),
    ("pixel", "stehen"): (RUND, ""), ("pixel", "schlafen"): (RUND, ""),
    ("pixel", "morse"): (BRAUCHBAR, "Bild 1–2 andere Ansicht (zum Betrachter)"),
    ("pixel", "tasse"): (BRAUCHBAR, "Bild 1–2 andere Ansicht"),
    # Opa
    ("opa", "idle"): (RUND, "ein Schritt (Blinzeln) 7,4-mal so groß wie die Atembilder"),
    ("opa", "walk"): (RUND, "kleine Schritte; Tempo im Spiel prüfen"),
    ("opa", "talk"): (RUND, "Rede-Schleife mit Armen, 9 Bilder, 19,7 % der Fläche"),
    ("opa", "werkbank"): (RUND, ""), ("opa", "panik"): (RUND, "berührt in 4 Bildern den Zellenrand"),
    # Welt 1
    ("toadi", "walk"): (BRAUCHBAR, "Rennzyklus, Fußlinie schwankt 6 px, 12 % kleiner als der Stand (A-04)"),
    ("gollo", "ringschachtel"): (BRAUCHBAR, "Bild 3–4 in der Hocke 23,4 % kleiner"),
    ("goblin_1", "pickel"): (SCHWACH, "2 Bilder, beide andere Zeichnung als der Stand (ohne grüne Jacke), Höhe springt 11,5 %"),
    ("minka", "idle"): (BRAUCHBAR, "blickt nach links, alle anderen Bögen nach rechts"),
    ("minka", "talk"): (BRAUCHBAR, "blickt nach links wie der Stand"),
    ("minka", "walk"): (SCHWACH, "22–91 rosa Randpixel je Bild, Beinfarbe wechselt je Bild, Schleife dunkel statt rosa, blickt andersherum als der Stand"),
    ("minka", "putzen"): (SCHWACH, "3 Bilder, Ansicht kippt (Bild 0 links, 1–2 rechts), Schleifennaht 2,6-fach"),
    ("huhn", "plustern"): (BRAUCHBAR, "3 Bilder, Bild 1 andere, größere Zeichnung"),
    ("huhn", "springen"): (BRAUCHBAR, "andere, feinere Zeichnung (pr-w1, Kandidaten)"),
    ("xxl_ziege", "kauen"): (SCHWACH, "andere Zeichnung, 6 px über der Fußlinie (A-01); ungenutzt"),
    ("xxl_ziege", "gehen"): (BRAUCHBAR, "Höhe schwankt (pr-w1: 9 %)"),
    ("waldemar", "musical"): (SCHWACH, "3 Bilder für die Gesangsnummer (pr-w1, Kandidaten)"),
    ("waldemar", "fussbad"): (SCHWACH, "2 Bilder (pr-w1, Kandidaten)"),
    ("zauberbesen", "max_wegfegen"): (RUND, "Max mitgemalt"),
    ("schwan", "fauchen"): (BRAUCHBAR, "3 Bilder, großer Sprung Bild 1→2"),
    ("alwin", "ruehren"): (BRAUCHBAR, "Kessel mitgemalt (R5-W1-21); Fußlinie −2 px"),
    ("schmiede_ziege", "drehen"): (BRAUCHBAR, "4 Bilder für die Wende"),
    ("huhn", "walk"): (SCHWACH, "Gang = dieselben vier Bilder wie der Stand (A-06, weiterhin offen)"),
    ("schwan", "walk"): (SCHWACH, "Gang = dieselben vier Bilder wie der Stand (A-06, weiterhin offen)"),
    ("smaugi", "walk"): (SCHWACH, "Gang = dieselben vier Bilder wie der Stand (A-06, weiterhin offen)"),
    ("zauberbesen", "walk"): (SCHWACH, "Gang = dieselben vier Bilder wie der Stand (A-06); der Besen fährt im Raumcode mit `fegen`"),
    ("uebungsbesen", "walk"): (SCHWACH, "Gang = dieselben vier Bilder wie der Stand (A-06)"),
    ("pixel_ziege", "walk"): (BRAUCHBAR, "dieselben vier Bilder wie der Stand; im Code durch `gehen` ersetzt"),
    ("schmiede_ziege", "walk"): (BRAUCHBAR, "Beine bewegen sich kaum (mittlerer Schritt 8,1); im Code durch `gehen` ersetzt"),
    ("xxl_ziege", "walk"): (BRAUCHBAR, "Beine bewegen sich kaum (mittlerer Schritt 2,7); im Code durch `gehen` ersetzt"),
    # Welt 2
    ("faecherwedler", "faecheln"): (SCHWACH, "3 Bilder für den ganzen Wedelbogen, Höhe schwankt 27,8 % (A-03/A-04)"),
    ("philosoph", "talk"): (SCHWACH, "Fass wechselt je Bild Farbe und Form (ΔRGB 22,7), Laterne erscheint und verschwindet, Schleifennaht 2,2-fach"),
    ("tiro", "talk"): (SCHWACH, "Ansicht springt von der Seite zur Dreiviertel-Ansicht (ΔRGB 17,0, 107 % der Fläche)"),
    ("steinmetz", "meisseln"): (BRAUCHBAR, "2 Bilder (R5-W2-03, Kandidaten pr-w2)"),
    ("hermes", "joggen"): (RUND, "Fußlinie schwankt 8 px (Flugphase)"),
    ("leonidas", "losrennen"): (BRAUCHBAR, "Jacke in Bild 4–6 dunkler; berührt in 2 Bildern den Rand; Fußlinie schwankt 14 px (Flugphase)"),
    ("schildkroete", "laufen"): (BRAUCHBAR, "heller als der Stand (ΔRGB 23)"),
    ("schildkroete", "kopf_einziehen"): (RUND, ""),
    ("hofkater", "talk"): (BRAUCHBAR, "Bild 2–3 andere Pose, 12 % kleiner (A-04)"),
    ("hofkater", "schwanz_zucken"): (BRAUCHBAR, "Schleifennaht 2,6-fach"),
    ("hofkater", "putzen"): (RUND, ""), ("hofkater", "weggehen"): (RUND, "berührt in 2 Bildern den Rand"),
    ("sobek_land", "hut_zurechtruecken"): (RUND, ""),
    ("archimedes", "zirkel"): (BRAUCHBAR, "4 Bilder mit großen Posenwechseln"),
    ("archimedes_handtuch", "heureka"): (RUND, ""),
    ("zeremonienmeister", "talk"): (BRAUCHBAR, "Posen-Reden; Papyrus erscheint beim Reden"),
    # Welt 3
    ("bernd", "davonschweben"): (BRAUCHBAR, "4 Bilder, Bild 2 andere Ansicht"),
    ("frau_regenschirm", "schimpfen"): (BRAUCHBAR, "5 Bilder mit Posenwechseln, Bild 4 geduckt"),
    ("schwarze_katze", "walk"): (BRAUCHBAR, "grauer als der Stand (56 % neue Farben)"),
    ("schwarze_katze", "idle"): (BRAUCHBAR, "ein Bild, Schrittpose"),
    ("rebellin", "essen"): (BRAUCHBAR, "Bild 2 andere Ansicht"),
    ("piepsi", "hochfahren"): (RUND, "Farbwechsel Rost → Weiß gewollt"),
    ("deckert", "notieren"): (RUND, ""),
    ("klon", "werfen"): (RUND, ""), ("klon", "treppe"): (RUND, ""),
    ("morphaeus", "fangen"): (BRAUCHBAR, "4 Bilder, Ausfallschritt ohne Zwischenbild"),
}

AMBIENTE_SICHT = {
    "w3_ratte": (SCHWACH, "Schleife aus Rennen, Sitzen, Rennen, Männchen, Sitzen und einem leeren Bild: beim Lauf über den Weg wechselt die Pose und die Ratte verschwindet je Folge 1/11 s"),
    "w3_hologramm": (BRAUCHBAR, "3 von 5 Nachbarbildern gleich"),
    "w3_hausmeister_rollen": (BRAUCHBAR, "2 von 5 Nachbarbildern gleich"),
    "ruderboot": (BRAUCHBAR, "Schleifennaht 1,7-fach"),
    "zuschauer_stadion": (BRAUCHBAR, "Schleifennaht 2,0-fach bei 4 Bildern/s"),
    "menge_agora": (BRAUCHBAR, "4 Bilder bei 2 Bildern/s"),
    "ofenfeuer": (RUND, "Naht 2,4-fach, aber Schritte sehr klein (14,7)"),
}


def zahl(z, k, d=0.0):
    try:
        return float(z.get(k, "") or d)
    except ValueError:
        return d


def regel(b, m, rede):
    """Urteil und Stichworte aus den Messwerten."""
    art, n = b["art"], int(b["bilder"])
    schleife = b["schleife"] == "ja"
    sw = []
    if m is None or int(zahl(m, "leer")) >= n:
        return ENTFAELLT, "ohne Bild (Figur ist nur Stimme)"
    schritt, ruck, naht = zahl(m, "schritt_mittel"), zahl(m, "ruck"), zahl(m, "naht_faktor")
    fuss, hoehe_abw, farbe = zahl(m, "stand_fuss_diff"), zahl(m, "stand_hoehe_abw_pct"), zahl(m, "farbe_d")
    rand = int(zahl(m, "rand"))
    if abs(fuss) >= 2 and art not in ("Gang/Fortbewegung",):
        sw.append(f"Fußlinie {fuss:+.0f} px zum Stand")
    if farbe >= 15:
        sw.append(f"Farbe ΔRGB {farbe:.0f} zum Stand")
    if rand >= 2:
        sw.append(f"berührt in {rand} Bildern den Zellenrand")
    if schleife and naht >= 2 and n >= 3:
        sw.append(f"Schleifennaht {naht:.1f}-fach")
    if n >= 5 and ruck >= 2.5:
        sw.append(f"größter Schritt {ruck:.1f}-fach")
    standbild = n == 1 or schritt < 0.3
    if art == "Stehen" or (art == "Altfassung" and b["animation"].startswith("idle")):
        if standbild:
            return BRAUCHBAR, "; ".join(["Standbild"] + sw)
        if n == 2:
            return BRAUCHBAR, "; ".join(["2 Bilder"] + sw)
        return (RUND if naht < 2.5 else BRAUCHBAR), "; ".join(sw)
    if art == "Reden" or (art == "Altfassung" and b["animation"].startswith("talk")):
        if b["animation"] == "rede_geste":
            return BRAUCHBAR, "; ".join([f"Posenwechsel, {n} Bilder"] + sw)
        bewegt = zahl(rede, "bewegt_pct") if rede else zahl(m, "bewegt_pct")
        einstieg = zahl(rede, "einstieg") if rede else zahl(m, "einstieg")
        if standbild:
            return SCHWACH, "; ".join(["kein Mund: Bilder gleich"] + sw)
        if bewegt < 30 and einstieg < 10:
            if hoehe_abw > 8:
                sw.append(f"{hoehe_abw:.0f} % Größenabweichung zum Stand")
            return (RUND if n >= 3 else BRAUCHBAR), "; ".join((["Mund am Stand"] if n >= 3 else ["Mund am Stand, 2 Bilder"]) + sw)
        if n <= 2 and einstieg >= 10:
            return SCHWACH, "; ".join([f"Reden = Wechsel zwischen 2 Ganzkörper-Posen, kein Mund am Stand ({bewegt:.0f} % der Fläche)"] + sw)
        if farbe >= 15:
            return SCHWACH, "; ".join([f"Posen-Reden ({bewegt:.0f} % der Fläche)"] + sw)
        return BRAUCHBAR, "; ".join([f"Posen-Reden, {n} Bilder, kein Mund am Stand ({bewegt:.0f} % der Fläche)"] + sw)
    if art == "Gang/Fortbewegung" or (art == "Altfassung" and "walk" in b["animation"]):
        if standbild or schritt < 1.5:
            return SCHWACH, "; ".join(["Gang aus Standbildern (A-06)"] + sw)
        if n >= 8 and ruck < 2 and naht < 2.2:
            return RUND, "; ".join(sw)
        if n >= 5:
            return BRAUCHBAR, "; ".join([f"{n} Bilder"] + sw)
        return BRAUCHBAR, "; ".join([f"nur {n} Bilder"] + sw)
    # Gesten und Schleifen
    if n <= 2:
        return BRAUCHBAR, "; ".join([f"Posenwechsel, {n} Bilder, kein Zwischenbild"] + sw)
    if n <= 4:
        return BRAUCHBAR, "; ".join([f"{n} Bilder"] + sw)
    if ruck < 2.5 and (not schleife or naht < 2.2):
        return RUND, "; ".join(sw)
    return BRAUCHBAR, "; ".join(sw)


def ambiente_regel(z):
    n = int(z["bilder"])
    ruck, naht = float(z["ruck"] or 0), float(z["naht_faktor"] or 0)
    schleife = z["ablauf"].startswith("schleife")
    if n <= 1:
        return ENTFAELLT, "Standbild"
    if n <= 3:
        return BRAUCHBAR, f"{n} Bilder"
    sw = []
    if schleife and int(z["leer"]) > 0:
        sw.append(f"{z['leer']} leeres Bild in der Schleife")
    if schleife and naht >= 1.6:
        sw.append(f"Schleifennaht {naht:.1f}-fach")
    if ruck >= 2.0:
        sw.append(f"größter Schritt {ruck:.1f}-fach (Blinken oder Blitz: gewollt)")
        return BRAUCHBAR if schleife and naht >= 2 else RUND, "; ".join(sw)
    return (BRAUCHBAR if sw else RUND), "; ".join(sw)


def main():
    bestand = list(csv.DictReader(open(ZIEL / "bestand.csv")))
    mess = {(z["figur"], z["animation"]): z for z in csv.DictReader(open(ZIEL / "messwerte.csv"))}
    reden = {(z["figur"], z["animation"]): z for z in csv.DictReader(open(ZIEL / "reden.csv"))}
    for b in bestand:
        key = (b["figur"], b["animation"])
        u, s = regel(b, mess.get(key), reden.get(key))
        aus = "Regel"
        if key in SICHT and u != ENTFAELLT:
            u, s2 = SICHT[key]
            s = s2
            aus = "Sicht"
        fig = b["figur"]
        if fig in GANG_TEMPO and GANG_TEMPO[fig][0] == b["animation"]:
            _, code, est = GANG_TEMPO[fig]
            text = f"Tempo: Code {code} px/s, Bogen geschätzt {est} px/s"
            if fig in TEMPO_PASST_NICHT:
                text += " (passt nicht, im Spiel prüfen)"
            s = "; ".join(x for x in (s, text) if x)
        if b["aufruf_status"].startswith("ungenutzt") and "ungenutzt" not in s:
            s = "; ".join(x for x in (s, "ungenutzt") if x)
        if b["art"] == "Altfassung":
            s = "; ".join(x for x in (s, "Altfassung, nicht im Spiel") if x)
        b["urteil"], b["schwaeche"], b["urteil_aus"] = u, s, aus
    felder = [f for f in bestand[0].keys()]
    with open(ZIEL / "bestand.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=felder)
        w.writeheader()
        w.writerows(bestand)

    amb = list(csv.DictReader(open(ZIEL / "ambiente.csv")))
    for z in amb:
        u, s = ambiente_regel(z)
        if z["streifen"] in AMBIENTE_SICHT:
            u, s = AMBIENTE_SICHT[z["streifen"]]
        if z["status"] != "genutzt":
            s = "; ".join(x for x in (s, z["status"]) if x)
        z["urteil"], z["schwaeche"] = u, s
    with open(ZIEL / "ambiente.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(amb[0].keys()))
        w.writeheader()
        w.writerows(amb)

    # Zählung
    def tabelle(zeilen, schluessel, titel):
        z = defaultdict(Counter)
        for b in zeilen:
            z[schluessel(b)][b["urteil"]] += 1
        aus = [f"| {titel} | Animationen | läuft rund | brauchbar | schwach | entfällt |", "| --- | --- | --- | --- | --- | --- |"]
        summe = Counter()
        for k in sorted(z):
            c = z[k]
            summe.update(c)
            aus.append(f"| {k} | {sum(c.values())} | {c[RUND]} | {c[BRAUCHBAR]} | {c[SCHWACH]} | {c[ENTFAELLT]} |")
        aus.append(f"| **Summe** | **{sum(summe.values())}** | **{summe[RUND]}** | **{summe[BRAUCHBAR]}** | **{summe[SCHWACH]}** | **{summe[ENTFAELLT]}** |")
        return "\n".join(aus)

    im_spiel = [b for b in bestand if b["art"] != "Altfassung"]
    amb_genutzt = [dict(z, art="Ambiente-Schleife" if z["ablauf"].startswith("schleife") else "Ambiente/Effekt einmalig")
                   for z in amb if z["status"] == "genutzt"]
    text = ["# Urteile: Zählung (erzeugt von an-a_urteil.py)", "",
            "## Figuren je Art (ohne Altfassungen)", "", tabelle(im_spiel, lambda b: b["art"], "Art"), "",
            "## Ambiente (nur genutzte Streifen)", "", tabelle(amb_genutzt, lambda b: b["art"], "Art"), "",
            "## Figuren je Abschnitt (ohne Altfassungen)", "", tabelle(im_spiel, lambda b: b["abschnitt"], "Abschnitt"), "",
            "## Altfassungen (nicht im Spiel)", "", tabelle([b for b in bestand if b["art"] == "Altfassung"], lambda b: b["abschnitt"], "Abschnitt"), "",
            "## Woher das Urteil stammt", "",
            f"- Regel aus Messwerten: {sum(1 for b in bestand if b['urteil_aus'] == 'Regel')}",
            f"- Sichtprüfung am Kontaktbogen (überschreibt die Regel): {sum(1 for b in bestand if b['urteil_aus'] == 'Sicht')}", "",
            "## Schwach (Figuren)", "", "| Abschnitt | Figur | Animation | Art | Schwäche | Aufruf |", "| --- | --- | --- | --- | --- | --- |"]
    for b in bestand:
        if b["urteil"] == SCHWACH:
            text.append(f"| {b['abschnitt']} | {b['figur']} | `{b['animation']}` | {b['art']} | {b['schwaeche']} | {b['aufruf_status']} |")
    text += ["", "## Schwach (Ambiente)", ""]
    for z in amb:
        if z["urteil"] == SCHWACH:
            text.append(f"- `{z['streifen']}` ({z['status']}): {z['schwaeche']}")
    (ZIEL / "urteile_zaehlung.md").write_text("\n".join(text) + "\n")
    print("\n".join(text))


if __name__ == "__main__":
    main()
