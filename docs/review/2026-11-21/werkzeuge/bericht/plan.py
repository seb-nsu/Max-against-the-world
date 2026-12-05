"""Bauplan des Berichts: welches Kapitel aus welchen Notiz-Abschnitten und Teilen besteht."""

# Exakte Doppelungen: derselbe Fehler, von mehreren Prüfern gemeldet. Der Hauptfund bleibt im
# Raum-Kapitel, die übrigen Zeilen stehen nur einmal, im Kapitel „Weltübergreifend“.
DOPPELT = {
    "S-01": {"titel": "Älteren Stand in derselben Sitzung laden: aufgehobene Gegenstände verschwinden",
             "haupt": "R5-P-01", "weitere": ["GD-W2-03"]},
    "S-02": {"titel": "Gesprächsmenü schneidet die letzte Option ab",
             "haupt": "R5-P-13", "weitere": ["GD-W1-01", "GD-W2-01", "GD-W3-01"]},
    "S-03": {"titel": "Zeigertext „Use X with UI_OBJ_…“ im deutschen Spiel",
             "haupt": "GD-P-02", "weitere": ["R5-W1-35"]},
    "S-04": {"titel": "Inventarleiste blättert nicht und läuft über",
             "haupt": "R5-W2-17", "weitere": ["GD-W1-03", "R5-W2-30"]},
    "S-05": {"titel": "Rechtsklick auf das Notizbuch gibt eine Ablehnungszeile",
             "haupt": "R5-P-05", "weitere": ["GD-W1-05"]},
    "S-06": {"titel": "Ein laufender Zuruf schluckt den nächsten Klick",
             "haupt": "R5-P-08", "weitere": ["GD-W1-04"]},
    "S-07": {"titel": "Die Reisetasche liegt selbst als packbarer Gegenstand im Pack-Fenster",
             "haupt": "R5-P-20", "weitere": ["R5-W1-33"]},
    "S-08": {"titel": "Archimedes bleibt nach dem Heureka außerhalb der Werkstatt",
             "haupt": "R5-W2-28", "weitere": ["R5-W2-22"]},
}

# Muster: verschiedene Stellen mit derselben Ursache oder Bauart. Die Zeilen bleiben im Raum,
# bekommen aber den Verweis auf das Muster.
MUSTER = {
    "M-01": {"titel": "Figuren stehen nach einer Szene außerhalb des Raums oder am falschen Platz",
             "ids": ["GD-W1-K1", "R5-W2-24", "R5-W2-28", "R5-W2-39", "R5-W2-40", "R5-W1-11", "R5-W2-32"]},
    "M-02": {"titel": "Speichern und Laden stellt nicht den ganzen Zustand wieder her",
             "ids": ["R5-P-01", "R5-P-19", "R5-W1-34", "R5-W2-06", "R5-RC-01", "R5-W3-22", "R5-W1-39", "R5-W1-43", "R5-W1-44"]},
    "M-03": {"titel": "Die Lösung steht im Auswahlmenü in Lösungsreihenfolge",
             "ids": ["R5-W1-29", "GD-W2-07", "R5-W2-11", "R5-W2-50", "R5-W3-04", "R5-W3-05"]},
    "M-04": {"titel": "Lange Szenen ohne Eingabe und ohne Bewegung",
             "ids": ["R5-P-27", "R5-P-30", "R5-W2-34", "R5-W3-25"]},
    "M-05": {"titel": "Handlung steht nur im Text, im Bild bewegt sich nichts",
             "ids": ["R5-W1-17", "R5-W1-27", "R5-W1-36", "R5-W1-37", "R5-W1-40", "R5-W2-25",
                     "R5-W2-29", "R5-W2-42", "R5-W2-51", "R5-W3-24", "R5-W3-26", "R5-W3-07", "R5-P-24"]},
    "M-06": {"titel": "Figuren stehen beim Reden ineinander",
             "ids": ["R5-P-12", "R5-P-23", "R5-P-28", "R5-W1-04", "GD-W2-05", "R5-W2-10", "R5-W3-17"]},
    "M-07": {"titel": "Übergaben und Aktionen aus der Ferne (kein Hingehen mit Gegenstand in der Hand)",
             "ids": ["R5-W2-16", "R5-W2-27", "R5-W2-49", "R5-W3-03", "R5-W3-12"]},
    "M-08": {"titel": "Ablehnungszeilen aus dem Ersatzpool an Rätselobjekten und Pflichtstellen",
             "ids": ["GD-P-03", "GD-P-07", "R5-P-21", "R5-P-26", "R5-W1-07", "R5-W1-31", "R5-W2-47",
                     "R5-W3-16", "R5-W3-23", "GD-W3-04"]},
    "M-09": {"titel": "Hilfe-Pfote und Notizbuch kennen den Stand nicht",
             "ids": ["R5-P-16", "GD-P-08", "R5-W1-01", "R5-W1-02", "R5-W1-03", "GD-W1-06", "GD-W1-11",
                     "GD-W1-12", "R5-W1-42", "R5-W2-01", "R5-W2-31", "R5-W2-48", "R5-W3-10", "R5-W3-18"]},
    "M-10": {"titel": "Zurufe und Zeilen passen nicht zum Zustand oder stören die Eingabe",
             "ids": ["R5-P-08", "R5-W2-21", "GD-W3-06", "R5-W3-02", "R5-W3-09", "R5-W3-11", "R5-W1-13",
                     "R5-W1-15", "R5-W2-05", "R5-W2-45", "R5-W2-46", "GD-W3-02", "GD-W3-05"]},
    "M-11": {"titel": "Platzhalter und unlesbare Schrift in Nahansichten und Pack-Fenster",
             "ids": ["R5-W1-06", "R5-W2-38", "R5-W1-32", "R5-W2-35", "R5-W2-26", "R5-W2-43"]},
}

WELTEN = {
    "prolog": {
        "notiz": "pr-p", "datei": "bericht/01-prolog.md", "titel": "Prolog, Menüs und Zwischenspiele",
        "regeln": [
            ("Übergreifend (alle Abschnitte)", ["alle", "viele"]),
            ("Hauptmenü, Pause, Optionen, Speichern und Laden, Notizbuch",
             ["hauptmenü", "pause", "optionen", "speichern", "notizbuch"]),
            ("Wohnzimmer", ["wohnzimmer"]),
            ("Treppenhaus", ["treppenhaus"]),
            ("Dachboden", ["dachboden"]),
            ("Zwischenspiele 1 bis 3 (Dachboden)", ["zwischenspiel"]),
        ],
        "fest": {"R5-P-09": "Übergreifend (alle Abschnitte)", "R5-P-13": "Übergreifend (alle Abschnitte)",
                 "GD-P-03": "Übergreifend (alle Abschnitte)"},
        "h3_regel": [("Zwischenspiel", "Zwischenspiele 1 bis 3 (Dachboden)")],
    },
    "welt1": {
        "notiz": "pr-w1", "datei": "bericht/02-welt-1.md", "titel": "Welt 1 „Schwurbelstein“",
        "regeln": [
            ("Übergreifend (alle Räume)", ["alle", "viele", "nahansichten", "notizbuch", "bergwerk bis"]),
            ("Dorfplatz", ["dorfplatz"]),
            ("Zauberstab-Laden", ["zauberstab"]),
            ("Taverne", ["taverne"]),
            ("Schmiede", ["schmiede"]),
            ("Troll-Brücke", ["trollbruecke"]),
            ("Zauberwald und Wasserschloss", ["zauberwald", "wasserschloss"]),
            ("Hoggelwarz (Klassenzimmer)", ["klassenzimmer"]),
            ("Luftschloss", ["luftschloss"]),
            ("Goblin-Bergwerk", ["bergwerk"]),
            ("Dunkler Turm: Turmkeller", ["turmkeller"]),
            ("Dunkler Turm: Smaugis Abstellkammern", ["abstellkammer"]),
            ("Dunkler Turm: Thronsaal", ["thronsaal"]),
            ("Welt-Ende und Zwischenspiel 1", ["dachboden", "welt-ende"]),
        ],
        "fest": {"R5-W1-04": "Übergreifend (alle Räume)", "R5-W1-05": "Übergreifend (alle Räume)",
                 "R5-W1-03": "Übergreifend (alle Räume)", "R5-W1-02": "Übergreifend (alle Räume)",
                 "R5-W1-11": "Übergreifend (alle Räume)", "R5-W1-39": "Übergreifend (alle Räume)",
                 "R5-W1-37": "Welt-Ende und Zwischenspiel 1", "R5-W1-34": "Übergreifend (alle Räume)",
                 "GD-W1-K1": "Zauberwald und Wasserschloss"},
        "h3_regel": [],
    },
    "welt2": {
        "notiz": "pr-w2", "datei": "bericht/03-welt-2.md", "titel": "Welt 2 „Antikodonien“",
        "regeln": [
            ("Übergreifend (Oberfläche, Inventar, Notizbuch, Speichern und Laden)", ["alle"]),
            ("Nil-Delta", ["nil_delta"]),
            ("Fähre", ["fähre"]),
            ("Thronsaal des Ramses", ["thronsaal"]),
            ("Palastküche", ["palastkueche"]),
            ("Sphinx", ["sphinx"]),
            ("Fährsteg Olympia", ["faehrsteg"]),
            ("Agora", ["agora"]),
            ("Startbüro", ["startbuero"]),
            ("Stadion", ["stadion"]),
            ("Hafen Syrakus und Werkstatt", ["werkstatt", "hafen"]),
            ("Grabhügel", ["grabhuegel"]),
            ("Zwischenspiel 2", ["dachboden"]),
        ],
        "fest": {"R5-W2-06": "Übergreifend (Oberfläche, Inventar, Notizbuch, Speichern und Laden)",
                 "R5-W2-12": "Übergreifend (Oberfläche, Inventar, Notizbuch, Speichern und Laden)",
                 "R5-W2-30": "Übergreifend (Oberfläche, Inventar, Notizbuch, Speichern und Laden)",
                 "R5-W2-40": "Fähre"},
        "h3_regel": [],
    },
    "welt3": {
        "notiz": "pr-w3", "datei": "bericht/04-welt-3.md", "titel": "Welt 3 „Neo-Neustadt 2099“",
        "regeln": [
            ("Übergreifend", ["alle", "inventarleiste"]),
            ("Unterstadt, Straße", ["unterstadt"]),
            ("Apothekengasse", ["apothekengasse"]),
            ("Stadtstraße (Simulation)", ["stadtstrasse"]),
            ("Küche der Orakel-Oma", ["kueche"]),
            ("Widerstandsbasis", ["widerstandsbasis"]),
            ("Kühlung", ["kuehlung"]),
            ("Laboreingang", ["laboreingang"]),
            ("Büro im 50. Stock", ["buero_50"]),
            ("Testkammer 1", ["testkammer_1"]),
            ("Testkammer 2", ["testkammer_2"]),
            ("Testkammer 3", ["testkammer_3"]),
            ("Kern", ["kern"]),
            ("Welt-Ende und Zwischenspiel 3", ["dachboden"]),
        ],
        "fest": {"R5-W3-18": "Übergreifend", "R5-W3-16": "Übergreifend",
                 "R5-W3-22": "Welt-Ende und Zwischenspiel 3", "R5-W3-25": "Welt-Ende und Zwischenspiel 3",
                 "GD-W3-01": "Übergreifend"},
        "h3_regel": [],
    },
}

KAPITEL = [
    ("bericht/01-prolog.md", "Prolog, Menüs und Zwischenspiele"),
    ("bericht/02-welt-1.md", "Welt 1"),
    ("bericht/03-welt-2.md", "Welt 2"),
    ("bericht/04-welt-3.md", "Welt 3"),
    ("bericht/05-welt-4.md", "Welt 4 – Skript und Dialoge"),
    ("bericht/06-animationen.md", "Animationen gesamt"),
    ("bericht/07-humor-und-ton.md", "Humor und Ton gesamt"),
    ("bericht/08-ki-klang.md", "KI-Klang der Dialoge"),
    ("bericht/09-weltuebergreifend.md", "Weltübergreifend"),
    ("bericht/10-lessons-learned.md", "Lessons Learned – Vorschläge"),
    ("bericht/11-workflow.md", "Workflow"),
    ("bericht/12-externe-quellen.md", "Externe Quellen und Werkzeuge"),
    ("bericht/13-top-10.md", "Top-10 je Welt und gesamt"),
]

KOPF = "[← Übersicht](../bericht.md)\n\n"


def _muster_von(fid):
    return [k for k, v in MUSTER.items() if fid in v["ids"]]


def _welt(B, schluessel, bloecke_vor, bloecke_nach):
    w = WELTEN[schluessel]
    alle = B.funde_einer_notiz(w["notiz"])
    weitere = {i: s for s, d in DOPPELT.items() for i in d["weitere"]}
    haupt = {d["haupt"]: s for s, d in DOPPELT.items()}
    ausgelagert = [f for f in alle if f["id"] in weitere]
    bleiben = [f for f in alle if f["id"] not in weitere]
    verweis = {}
    for f in bleiben:
        marken = ([haupt[f["id"]]] if f["id"] in haupt else []) + _muster_von(f["id"])
        if marken:
            verweis[f["id"]] = ", ".join(marken)
    raeume = {}
    for f in bleiben:
        ziel = None
        for anfang, raum in w["h3_regel"]:
            if f["h3"].startswith(anfang):
                ziel = raum
        if f["h2"].startswith("Funde: übergreifend") and f["id"] not in w["fest"]:
            ziel = ziel or w["regeln"][0][0]
        ziel = w["fest"].get(f["id"]) or ziel or B.raum_zuordnen(f, w["regeln"], w["fest"])
        raeume.setdefault(ziel, []).append(f)
    text = [KOPF, f"# {w['titel']}\n"]
    text.append(f"**Zählung dieses Kapitels:** {B.zahlensatz(bleiben)}"
                + (f"; dazu {len(ausgelagert)} Bestätigungen von Sammelfunden, die im Kapitel "
                   f"[Weltübergreifend](09-weltuebergreifend.md) stehen "
                   f"({', '.join(sorted({f['id'] for f in ausgelagert}))})." if ausgelagert else ".") + "\n")
    text += bloecke_vor
    text.append("## Funde je Raum\n")
    text.append("Sortiert nach Priorität. Belegpfade gelten ab `docs/review/2026-11-21/`. "
                "„S-…“ und „M-…“ verweisen auf Sammelfunde und Muster im Kapitel "
                "[Weltübergreifend](09-weltuebergreifend.md).\n")
    for titel, _ in w["regeln"]:
        liste = raeume.pop(titel, [])
        text.append(f"### {titel}\n")
        if liste:
            text.append(f"{B.zahlensatz(liste)}.\n")
            text.append(B.fundtabelle(liste, verweis))
        else:
            text.append("*Keine eigenen Funde in diesem Raum. Die übergreifenden Funde gelten auch hier.*\n")
    for rest, liste in raeume.items():
        B.MELDUNGEN.append(f"Raum ohne Regel: {rest}")
        text.append(f"### {rest}\n")
        text.append(B.fundtabelle(liste, verweis))
    text += bloecke_nach
    return "\n".join(text), bleiben, ausgelagert


def ganze_notiz(B, kuerzel, ab=None, ebene=2):
    """Alle Abschnitte (## …) einer Notiz ab der Überschrift `ab`, um eine Ebene verschoben."""
    out, an = [], ab is None
    for z in B.notiz(kuerzel):
        e = B._ebene(z)
        if e == 2:
            t = z[3:].strip()
            if ab and t.startswith(ab):
                an = True
        if not an or z.strip() == "FERTIG":
            continue
        if e:
            out.append("#" * min(6, e - 2 + ebene) + " " + z[e + 1:].strip())
        else:
            out.append(z)
    if not out:
        B.MELDUNGEN.append(f"Notiz leer oder Abschnitt fehlt: {kuerzel} ab {ab}")
        return "> *Dieser Durchgang ist noch nicht abgeschlossen.*\n"
    return B.verlinken("\n".join(out).strip() + "\n")


def bauen(B):
    A = B.abschnitt
    T = B.teil
    aus = {}
    alle_bleiben, alle_ausgelagert = [], []

    # ---------------- Prolog
    text, bl, au = _welt(B, "prolog", [
        T("01-prolog-einordnung.md"),
        A("pr-p", "Rätselübersicht"),
    ], [
        "## Sackgassen, Reihenfolgen, Speichern und Laden\n",
        A("pr-p", "Sackgassen-Suche Prolog", ohne_kopf=True),
        "## Zwischenspiele: Ablauf\n",
        A("pr-p", "Zwischenspiel 1 (Dachboden nach Welt 1)", ebene=3, ohne_funde=True),
        A("pr-p", "Zwischenspiele 2 und 3", ebene=3, ohne_funde=True),
        A("pr-p", "Animationen", neu="Animationen im Prolog (Sicht des Welt-Prüfers)"),
        A("an-a", "Prolog", ebene=3, neu="Aus den Dateien: Prolog (Animations-Durchgang A)", fehlt_ok=True),
        A("an-a", "Zwischenspiele", ebene=3, neu="Aus den Dateien: Zwischenspiele (Animations-Durchgang A)", fehlt_ok=True),
        A("an-b", "Prolog", ebene=3, neu="Im laufenden Spiel: Prolog (Animations-Durchgang B)", fehlt_ok=True),
        "Die Funde zu Max, Pixel und Opa, die in allen Abschnitten gelten, und die Rangliste stehen im Kapitel [Animationen gesamt](06-animationen.md).\n",
        A("pr-p", "Zeitmessungen"),
        A("pr-p", "Frühere Funde, Stand heute"),
        A("pr-p", "Nicht bestätigt"),
        A("pr-p", "Gut gelöst"),
        A("pr-p", "Nicht geprüft"),
    ])
    aus["bericht/01-prolog.md"] = text
    alle_bleiben += bl
    alle_ausgelagert += au
    zahlen = {"Prolog, Menüs, Zwischenspiele": bl}

    # ---------------- Welt 1
    text, bl, au = _welt(B, "welt1", [
        T("02-welt1-einordnung.md"),
        A("pr-w1", "Rätselübersicht des Klickwegs", neu="Rätselübersicht (Klickweg)"),
    ], [
        A("pr-w1", "T2.2", neu="Hilfe-Pfote, alle drei Stufen je Schritt", fehlt_ok=True),
        A("pr-w1", "T2.3", neu="Englisch im Spiel", fehlt_ok=True),
        A("pr-w1", "T2.4", neu="Speichern und Laden mitten in den Ketten", fehlt_ok=True),
        A("pr-w1", "T2.5", neu="Reihenfolgen und Varianten, Ankunftsszene", fehlt_ok=True),
        A("pr-w1", "T2.6", neu="Figuren außerhalb des Raums", fehlt_ok=True),
        A("pr-w1", "Animationen", neu="Animationen in Welt 1 (Sicht des Welt-Prüfers)"),
        A("an-a", "Welt 1", ebene=3, neu="Aus den Dateien: Welt 1 (Animations-Durchgang A)", fehlt_ok=True),
        A("an-b", "Welt 1", ebene=3, neu="Im laufenden Spiel: Welt 1 (Animations-Durchgang B)", fehlt_ok=True),
        "Die Funde zu Max, Pixel und Opa, die in allen Abschnitten gelten, und die Rangliste stehen im Kapitel [Animationen gesamt](06-animationen.md).\n",
        A("pr-w1", "Zeitmessungen"),
        A("pr-w1", "T2.1", neu="Frühere Funde, Stand heute", fehlt_ok=True)
        or A("pr-w1", "Frühere Funde, Stand heute"),
        A("pr-w1", "Nicht bestätigt"),
        A("pr-w1", "Gut gelöst"),
        A("pr-w1", "Nicht geprüft"),
        A("pr-w1", "T2.7", ebene=3, neu="Nicht geprüft, Stand nach dem zweiten Durchgang", fehlt_ok=True),
    ])
    aus["bericht/02-welt-1.md"] = text
    alle_bleiben += bl
    alle_ausgelagert += au
    zahlen["Welt 1"] = bl

    # ---------------- Welt 2
    text, bl, au = _welt(B, "welt2", [
        T("03-welt2-einordnung.md"),
        A("pr-w2", "Hauptfrage"),
        A("pr-w2", "A. Ursache der Blocker", neu="Ursache der Blocker R5-W2-24 und R5-W2-28 (und von GD-W1-K1)", fehlt_ok=True),
        A("pr-w2", "B. Die Umgehung", neu="Der Lauf mit Umgehung", ohne_funde=True, fehlt_ok=True),
        A("pr-w2", "Rätselübersicht des Klickwegs", neu="Rätselübersicht (Klickweg)"),
    ], [
        A("pr-w2", "Weltübergreifende Funde, in Welt 2"),
        A("pr-w2", "Animationen", neu="Animationen in Welt 2 (Sicht des Welt-Prüfers)"),
        A("an-a", "Welt 2", ebene=3, neu="Aus den Dateien: Welt 2 (Animations-Durchgang A)", fehlt_ok=True),
        A("an-b", "Welt 2", ebene=3, neu="Im laufenden Spiel: Welt 2 (Animations-Durchgang B)", fehlt_ok=True),
        "Die Funde zu Max, Pixel und Opa, die in allen Abschnitten gelten, und die Rangliste stehen im Kapitel [Animationen gesamt](06-animationen.md).\n",
        A("pr-w2", "Zeitmessungen"),
        A("pr-w2", "Frühere Funde, Stand heute"),
        A("pr-w2", "Nicht bestätigt"),
        A("pr-w2", "Gut gelöst"),
        A("pr-w2", "Nicht geprüft"),
    ])
    aus["bericht/03-welt-2.md"] = text
    alle_bleiben += bl
    alle_ausgelagert += au
    zahlen["Welt 2"] = bl

    # ---------------- Welt 3
    text, bl, au = _welt(B, "welt3", [
        T("04-welt3-einordnung.md"),
        A("pr-w3", "Hauptfrage"),
        A("pr-w3", "Rätselübersicht"),
    ], [
        A("pr-w3", "Raum für Raum: Grafik"),
        A("pr-w3", "Raum für Raum: Ansehen und Benutzen"),
        A("pr-w3", "Nahansichten auf Deutsch und Englisch"),
        A("pr-w3", "Sackgassen-Suche"),
        A("pr-w3", "Hilfe-Pfote an jedem Schritt"),
        A("pr-w3", "Zwischenspiel 3 im Spielfluss"),
        A("pr-w3", "Lauf vom Stand"),
        A("pr-w3", "Weltübergreifende Funde, in Welt 3"),
        A("pr-w3", "Animationen", neu="Animationen in Welt 3 (Sicht des Welt-Prüfers)"),
        A("an-a", "Welt 3", ebene=3, neu="Aus den Dateien: Welt 3 (Animations-Durchgang A)", fehlt_ok=True),
        A("an-b", "Welt 3", ebene=3, neu="Im laufenden Spiel: Welt 3 (Animations-Durchgang B)", fehlt_ok=True),
        "Die Funde zu Max, Pixel und Opa, die in allen Abschnitten gelten, und die Rangliste stehen im Kapitel [Animationen gesamt](06-animationen.md).\n",
        A("pr-w3", "Zeitmessungen"),
        A("pr-w3", "Frühere Funde, Stand heute"),
        A("pr-w3", "Nicht bestätigt"),
        A("pr-w3", "Gut gelöst"),
        A("pr-w3", "Nicht geprüft"),
    ])
    aus["bericht/04-welt-3.md"] = text
    alle_bleiben += bl
    alle_ausgelagert += au
    zahlen["Welt 3"] = bl

    # ---------------- Welt 4
    w4 = B.funde_einer_notiz("w4")
    zahlen["Welt 4 (nur Text)"] = w4
    aus["bericht/05-welt-4.md"] = "\n".join([
        KOPF, "# Welt 4 – Skript und Dialoge\n",
        f"**Zählung dieses Kapitels:** {B.zahlensatz(w4)}. Welt 4 ist nicht gebaut; geprüft wurden Skript, "
        "Rätsel-Dokument, Dialogdaten und der Code-Entwurf als Text.\n",
        T("05-welt4-einordnung.md"),
        A("w4", "Top-10 der Funde zu Welt 4"),
        A("w4", "Block A", neu="Handlung, roter Faden, Anschluss an Welt 3 und Finale"),
        A("w4", "Block B", neu="Dialoge je Raum"),
        A("w4", "Block C", neu="Rätsel"),
        A("pr-w3", "Stichprobe Welt 4", ebene=3, neu="R5-W4-11 im laufenden Spiel nachgestellt (Prüfer Welt 3)"),
        A("w4", "Block D", neu="Umsetzbarkeit"),
        A("w4", "Stimmprofile im Vergleich zu den Vorwelten"),
        A("w4", "Lokalisierung"),
        "Der KI-Klang von Welt 4 steht im Kapitel [KI-Klang der Dialoge](08-ki-klang.md), Anspielungen und "
        "Running Gags im Kapitel [Humor und Ton gesamt](07-humor-und-ton.md).\n",
        A("w4", "Frühere Funde, Stand heute"),
        A("w4", "Gut gelöst"),
        A("w4", "Nicht geprüft"),
    ])

    # ---------------- Animationen
    aus["bericht/06-animationen.md"] = "\n".join([
        KOPF, "# Animationen gesamt\n",
        T("06-animationen-gesamt.md"),
        "## Durchgang A: Bestand und Ablauf aus den Dateien\n",
        A("an-a", "Kurzfassung", ebene=3),
        A("an-a", "A. Bestand", ebene=3, neu="Bestand"),
        A("an-a", "B. Ablauf", ebene=3, neu="Ablauf, gemessen an den Bögen"),
        A("an-a", "C. Sichtprüfung", ebene=3, neu="Sichtprüfung"),
        A("an-a", "Übergreifend: Max, Pixel, Opa", ebene=3, neu="Funde zu Max, Pixel und Opa (gelten für alle Abschnitte)"),
        "Die Funde je Welt stehen in den Kapiteln der Welten im Abschnitt „Animationen“.\n",
        A("an-a", "Ambiente über alle Welten", ebene=3),
        A("an-a", "Rangliste", ebene=3),
        A("an-a", "Frühere Funde, Stand heute", ebene=3, neu="Frühere Animations-Funde, Stand heute"),
        A("an-a", "Gut gelöst", ebene=3),
        A("an-a", "Nicht geprüft", ebene=3),
        "## Durchgang B: Animationen im laufenden Spiel\n",
        A("an-b", "Wie geprüft wurde", ebene=3),
        A("an-b", "Übergreifend", ebene=3, neu="Ergebnis über alle Welten"),
        A("an-b", "Funde", ebene=3, neu="Alle Funde aus Durchgang B", genau=True),
        "Die Szenenlisten je Welt stehen in den Kapiteln der Welten im Abschnitt „Animationen“.\n",
        A("an-b", "Fehlende Animationen mit der größten Wirkung", ebene=3),
        A("an-b", "Frühere Funde, Stand heute", ebene=3, neu="Frühere Animations-Funde im Spiel, Stand heute"),
        A("an-b", "Gut gelöst", ebene=3, neu="Gut gelöst (im Spiel gesehen)"),
        A("an-b", "Kandidaten für bessere Animationen", ebene=3, neu="Kandidaten für bessere Animationen (Durchgang B)"),
        A("an-b", "Nicht geprüft", ebene=3, neu="Nicht geprüft (Durchgang B)"),
        "## Kandidaten für bessere Animationen (aus den Welt-Durchgängen)\n",
        A("pr-p", "Kandidaten für bessere Animationen", ebene=3, neu="Prolog"),
        A("pr-w1", "Kandidaten für bessere Animationen", ebene=3, neu="Welt 1"),
        A("pr-w2", "Kandidaten für bessere Animationen", ebene=3, neu="Welt 2"),
        A("pr-w3", "Kandidaten für bessere Animationen", ebene=3, neu="Welt 3"),
    ])

    zahlen["Animationen"] = B.funde_einer_notiz("an-a") + B.funde_einer_notiz("an-b")

    # ---------------- Humor und Ton
    aus["bericht/07-humor-und-ton.md"] = "\n".join([
        KOPF, "# Humor und Ton gesamt\n",
        T("07-humor-gesamt.md"),
        "## Stimmen der Figuren\n",
        A("tx-a", "Stimmen der Figuren", ebene=3, neu="Prolog, Zwischenspiele, Welt 1"),
        A("tx-b", "Stimmen der Figuren", ebene=3, neu="Welt 2 und Welt 3"),
        A("w4", "Stimmprofile im Vergleich zu den Vorwelten", ebene=3, neu="Welt 4"),
        "## Anspielungen und Filmzitate\n",
        A("tx-a", "Anspielungen und Filmzitate", ebene=3, neu="Prolog, Zwischenspiele, Welt 1"),
        A("tx-b", "Anspielungen und Filmzitate", ebene=3, neu="Welt 2 und Welt 3"),
        A("w4", "Anspielungen und Filmzitate", ebene=3, neu="Welt 4"),
        "## Running Gags\n",
        A("tx-a", "Running Gags", ebene=3, neu="Prolog, Zwischenspiele, Welt 1"),
        A("tx-b", "Running Gags", ebene=3, neu="Welt 2 und Welt 3"),
        A("w4", "Running Gags, fortgeschrieben", ebene=3, neu="Welt 4"),
        "## Gut gelöst: Belegzeilen\n",
        A("tx-a", "Gut im Prolog", ebene=3, neu="Prolog"),
        A("tx-a", "Gut in den Zwischenspielen", ebene=3, neu="Zwischenspiele"),
        A("tx-b", "Gut in Welt 2", ebene=3, neu="Welt 2"),
        A("tx-b", "Gut in Welt 3", ebene=3, neu="Welt 3"),
        A("tx-a", "Gut gelöst", ebene=3, neu="Gut gelöst, Texte Prolog bis Welt 1"),
        A("tx-b", "Gut gelöst", ebene=3, neu="Gut gelöst, Texte Welt 2 und 3"),
    ])

    # ---------------- KI-Klang
    txa, txb = B.funde_einer_notiz("tx-a"), B.funde_einer_notiz("tx-b")
    zahlen["Texte Prolog bis Welt 1"] = txa
    zahlen["Texte Welt 2 und 3"] = txb
    aus["bericht/08-ki-klang.md"] = "\n".join([
        KOPF, "# KI-Klang der Dialoge\n",
        f"**Zählung dieses Kapitels:** Prolog, Zwischenspiele, Welt 1, System: {B.zahlensatz(txa)}. "
        f"Welt 2 und 3: {B.zahlensatz(txb)}. Welt 4 steht in der Zählung des Kapitels Welt 4.\n",
        T("08-ki-klang-gesamt.md"),
        A("tx-a", "Arbeitsweise", neu="Arbeitsweise und Prüfkatalog"),
        A("tx-a", "Prolog"),
        A("tx-a", "Zwischenspiele"),
        A("tx-a", "Welt 1"),
        A("tx-a", "System und Oberfläche"),
        A("tx-b", "Welt 2: Funde je Raum", neu="Welt 2"),
        A("tx-b", "Welt 3: Funde je Raum", neu="Welt 3"),
        A("w4", "Block E", neu="Welt 4"),
        "## Lokalisierung (Englisch)\n",
        A("tx-a", "Lokalisierung, Zusammenfassung", ebene=3, neu="Prolog, Zwischenspiele, Welt 1"),
        A("tx-b", "Lokalisierung, Zusammenfassung", ebene=3, neu="Welt 2 und Welt 3"),
        "## Frühere Textfunde, Stand heute\n",
        A("tx-a", "Frühere Funde, Stand heute", ebene=3, neu="Prolog und Welt 1"),
        A("tx-b", "Frühere Funde Welt 2", ebene=3),
        A("tx-b", "Frühere Funde Welt 3", ebene=3),
        "## Nicht geprüft\n",
        A("tx-a", "Nicht geprüft", ebene=3, neu="Prolog, Zwischenspiele, Welt 1"),
        A("tx-b", "Nicht geprüft", ebene=3, neu="Welt 2 und Welt 3"),
    ])

    # ---------------- Weltübergreifend
    nach_id = {}
    for f in alle_bleiben + alle_ausgelagert + w4:
        nach_id.setdefault(f["id"], []).append(f)
    sammel = ["## Sammelfunde: derselbe Fehler, mehrfach gemeldet\n",
              "Jeder dieser Fehler ist von mehreren Prüfern unabhängig gefunden worden. Der Hauptfund steht "
              "im Kapitel der Welt, in der er zuerst belegt ist; die Bestätigungen aus den anderen Welten "
              "stehen nur hier.\n"]
    for sid, d in DOPPELT.items():
        h = nach_id.get(d["haupt"], [None])[0]
        prio = h["prio"] if h else "?"
        sammel.append(f"### {sid}: {d['titel']}\n")
        sammel.append(f"Hauptfund: **{d['haupt']}** ({prio}). Bestätigt durch: {', '.join(d['weitere'])}.\n")
        zeilen = [f for i in d["weitere"] for f in nach_id.get(i, []) if f in alle_ausgelagert]
        sammel.append(B.fundtabelle(zeilen))
    muster = ["| Muster | Worum es geht | Funde |", "| --- | --- | --- |"]
    for mid, d in MUSTER.items():
        vorhanden = [i for i in d["ids"] if i in nach_id]
        fehlen = [i for i in d["ids"] if i not in nach_id]
        for i in fehlen:
            B.MELDUNGEN.append(f"Muster {mid}: ID {i} nicht gefunden")
        muster.append(f"| {mid} | {d['titel']} | {', '.join(vorhanden)} |")
    aus["bericht/09-weltuebergreifend.md"] = "\n".join([
        KOPF, "# Weltübergreifend\n",
        T("09-weltuebergreifend.md"),
        "\n".join(muster) + "\n",
        T("09-muster-erlaeuterung.md"),
        "\n".join(sammel),
    ])

    # ---------------- Lessons Learned
    ll = [KOPF, "# Lessons Learned – Vorschläge\n",
          "`docs/lessons-learned.md` ist nicht geändert. Hier stehen die Vorschläge aller Prüfer, "
          "erst die Auswahl, dann vollständig je Prüfer.\n",
          T("10-lessons-auswahl.md"),
          "## Abgleich mit dem bestehenden Dokument (Workflow-Prüfer)\n",
          A("wf", "Vorschläge für die Lessons Learned", ohne_kopf=True, ebene=2)]
    ll.append("## Vorschläge je Prüfer\n")
    for k, name in [("pr-p", "Prolog, Menüs, Zwischenspiele"), ("pr-w1", "Welt 1"), ("pr-w2", "Welt 2"),
                    ("pr-w3", "Welt 3"), ("w4", "Welt 4"), ("tx-a", "Texte Prolog bis Welt 1"),
                    ("tx-b", "Texte Welt 2 und 3"), ("ext", "Externe Quellen"),
                    ("an-a", "Animationen aus den Dateien"), ("an-b", "Animationen im Spiel")]:
        ll.append(A(k, "Vorschläge für die Lessons Learned", ebene=3, neu=name, fehlt_ok=k.startswith("an")))
    aus["bericht/10-lessons-learned.md"] = "\n".join(ll)

    # ---------------- Workflow
    wf = B.funde_einer_notiz("wf")
    zahlen["Workflow"] = wf
    aus["bericht/11-workflow.md"] = "\n".join([
        KOPF, "# Workflow\n",
        f"**Zählung dieses Kapitels:** {B.zahlensatz(wf)}.\n",
        T("11-workflow-einordnung.md"),
        A("wf", "Block A", neu="Warum findet der automatische Durchspieltest Sackgassen nicht?"),
        A("wf", "Abgleich mit den Notizen der Durchspieler"),
        A("wf", "Block B", neu="Prüfwerkzeuge und der echte Mauszeiger"),
        A("wf", "Block C", neu="Die Pipeline in Zahlen"),
        A("wf", "Block W", neu="Funde"),
        A("wf", "Block D", neu="Verbesserungen nach Aufwand und Nutzen"),
        A("wf", "Frühere Funde, Stand heute"),
        A("wf", "Gut gelöst"),
        A("wf", "Nicht geprüft"),
    ])

    # ---------------- Externe Quellen
    ext = B.funde_einer_notiz("ext")
    zahlen["Externe Quellen und Werkzeuge"] = ext
    aus["bericht/12-externe-quellen.md"] = "\n".join([
        KOPF, "# Externe Quellen und Werkzeuge\n",
        f"**Zählung dieses Kapitels:** {B.zahlensatz(ext)}.\n",
        T("12-externe-einordnung.md"),
        A("ext", "0. Ausgangslage aus dem Repo", neu="Ausgangslage aus dem Repo"),
        A("ext", "1. Animationen gegen externe Quellen"),
        A("ext", "2. Synfig Studio"),
        A("ext", "3. Lippensynchronisierung"),
        A("ext", "4. Musik: ACE-Step 1.5"),
        A("ext", "5. Nachtrag 2.12.: ozz-animation", neu="5. ozz-animation"),
        A("ext", "Funde im Überblick"),
        A("ext", "Gut gelöst"),
        A("ext", "Nicht geprüft / nicht bestätigt"),
        A("ext", "Vorschläge für `docs/quellen.md`"),
        A("ext", "Quellenverzeichnis"),
    ])

    # ---------------- Top-10
    aus["bericht/13-top-10.md"] = "\n".join([KOPF, "# Top-10 je Welt und gesamt\n", T("13-top-10.md")])

    # ---------------- Einstieg
    krit = [f for f in alle_bleiben + w4 if f["prio"] == "kritisch"]
    kopfzeilen = ["| Kapitel | Funde | kritisch | wichtig | kosmetisch |", "| --- | ---: | ---: | ---: | ---: |"]
    summe = [0, 0, 0, 0]
    for name, liste in zahlen.items():
        n, k, w, c = B.zaehlen(liste)
        summe = [summe[0] + n, summe[1] + k, summe[2] + w, summe[3] + c]
        kopfzeilen.append(f"| {name} | {n} | {k} | {w} | {c} |")
    kopfzeilen.append(f"| **Summe** | **{summe[0]}** | **{summe[1]}** | **{summe[2]}** | **{summe[3]}** |")
    inhalt = "\n".join(f"{n}. [{t}]({d})" for n, (d, t) in enumerate(KAPITEL, 1))
    krit_tab = B.fundtabelle(krit).replace("](../", "](")
    aus["bericht.md"] = "\n".join([
        "# Senior-Review Couch Quest: Prolog bis Welt 4\n",
        T("00-kopf.md"),
        "## Zusammenfassung\n",
        T("00-zusammenfassung.md"),
        "## Alle kritischen Funde\n",
        T("00-kritisch-einleitung.md"),
        krit_tab,
        "## Zahlen\n",
        "\n".join(kopfzeilen) + "\n",
        T("00-zahlen-anmerkung.md"),
        "## Reality-Check\n",
        T("00-reality-check.md"),
        "## Inhalt\n",
        inhalt + "\n",
        T("00-schluss.md"),
    ])
    return aus
