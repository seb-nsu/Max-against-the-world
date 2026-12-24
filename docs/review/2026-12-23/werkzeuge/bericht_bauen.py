#!/usr/bin/env python3
"""Baut die Kapitel 02 (Welt 4), 03 (Finale), 05 (Humor und Ton) und 06 (KI-Klang) des Berichts
aus den Notizen der Teilprüfer. Kapitel 6 beginnt mit dem Nachtrag des Hauptprüfers (`notizen/hz-gesamt.md`).

Die Fundtabellen stehen in den Notizen (`notizen/w4a.md`, `w4b.md`, `fi.md`, `tx.md`). Dieses Skript
ordnet die Funde nach Räumen, trägt das Ergebnis der Nachprüfung des Hauptprüfers ein und schreibt die
Kapiteldateien nach `bericht/`. Die Texte der Funde werden nicht verändert.

Aufruf: python3 docs/review/2026-12-23/werkzeuge/bericht_bauen.py
"""
from __future__ import annotations

import re
from pathlib import Path

WURZEL = Path(__file__).resolve().parents[1]
NOTIZEN = WURZEL / "notizen"
ZIEL = WURZEL / "bericht"

# Ergebnis der Nachprüfung im Spiel (Hauptprüfer, notizen/nachpruefung.md)
NACH = {
    "R6-W4-203": "Größe bestätigt (10 × 10 px); Auffindbarkeit nicht neu gespielt",
    "R6-W4-209": "bestätigt (Lage der Fläche)",
    "R6-W4-215": "nicht neu gespielt, Einschätzung des Teilprüfers",
    "R6-FI-01": "bestätigt, vom Hauptprüfer auf kritisch gehoben",
    "R6-FI-13": "teilweise: Max vor der Maschine gesehen, Zeldina und Roboter in diesem Stand nicht",
    "R6-FI-15": "bestätigt bis auf die zweite Auflösung (nicht neu gespielt)",
    "R6-FI-16": "bestätigt (am Code)",
    "R6-TX-01": "bestätigt (am Text)",
}
for _n in list(range(101, 114)) + [201, 202, 204, 205, 206, 207, 208, 210, 211, 212, 213, 214]:
    NACH.setdefault(f"R6-W4-{_n}", "bestätigt")
for _n in range(2, 15):
    NACH.setdefault(f"R6-FI-{_n:02d}", "bestätigt")
NACH.setdefault("R6-TX-02", "bestätigt")

HOCH = {"R6-FI-01": "kritisch"}

RAUM_W4 = [
    ("Übergang aus Welt 3 (Zwischenspiel 3)", [129]),
    ("testbild", [124]),
    ("rauschen", [120]),
    ("gluecksrad", [101, 110, 113, 114, 116, 118]),
    ("sitcom_kueche", [106, 107, 117]),
    ("savanne", [108, 111, 112, 115, 125, 126]),
    ("friedhof", [105, 109]),
    ("spukhaus_keller", [201, 202, 203, 226]),
    ("spukhaus_halle", [205, 216, 221]),
    ("kapitolis", [210, 218, 220]),
    ("fondue_fabrik", [209, 219, 227]),
    ("werbespot_set", [206, 207, 208, 222]),
    ("empfang", [211, 212]),
    ("kellerarchiv", []),
    ("zappmanns_studio", [213, 214, 217, 229]),
    (
        "Ganze Welt und mehrere Räume",
        [102, 103, 104, 204, 215, 119, 121, 122, 123, 127, 128, 130, 223, 224, 225, 228, 230],
    ),
]

URTEIL_W4 = {
    "Übergang aus Welt 3 (Zwischenspiel 3)": "Packen und Abreise laufen. Wer die Wahlfächer leer lässt, kommt trotzdem durch Welt 4.",
    "testbild": "R1 ist lösbar, Größen stimmen (Max 139 bis 155 px, Tür 152, Flimmer 43, Pixel 51). Die Ankunft läuft 2 min 45 s ohne Eingabe. Animationen: Flimmer ist die beste Nebenfigur der Welt; das Einrasten der Balken hat kein Bild (R6-FA-17).",
    "rauschen": "Stimmig (Pixel 57 px, Flimmer 51, Türen 195). Als Pixel spielbar, Speichern und Laden halten.",
    "gluecksrad": "Quiz (R2) und Bonusrunde (R9) sind lösbar, falsche Antworten kosten nichts. Hier liegt die eine Sackgasse der Welt (R6-W4-101). Größen stimmig, die Figuren sind rund ein Fünftel größer als in der Küche (Max 174 px, Gerd 189, Experte 184), das passt zur Bühne.",
    "sitcom_kueche": "Familie und Möbel passen (Max 141 bis 148 px, Vater 149, Mutter 147, Sohn 146, Tür 195, Theke 83). R3 löst sich weiter fast von selbst. Zwei Einbaufehler: der Kommissar als Gast und der verdeckte Käse.",
    "savanne": "Das größte Rätsel der Welt (R4a bis R4d) ist fair und in jeder Reihenfolge lösbar, die Kamera folgt den Sprechern. Links stimmen die Größen (Gepard 85 px, Hyäne 95, Löwe 90 × 111), die Flamingos sind mit 59 px klein (R6-AN-104), das Nashorn rechts ist deutlich zu klein. Die Überführung, der Höhepunkt des Raums, spielt zur Hälfte außerhalb des Bildes.",
    "friedhof": "R5a und R5b sind lösbar, das Rückspulen ist zu sehen (der Zombie sinkt ins Grab und steht wieder auf). Größen stimmig (Max 151 px, Zombie 145, Grabsteine rund 60). Der Tanz ist nur über Flimmers Angebot gewonnen; ob er in Spieltempo zu schaffen ist, ist nicht beurteilt.",
    "spukhaus_keller": "Ankunft, Tür, Fernseher und Kassetten haben eigene Zeilen, die Pfote passt in allen drei Stufen. Der Geist ist mit 60 px klein gegen Max (141). Die Bild-in-Bild-Szene der Genre-Tür ist die härteste Stelle der zweiten Hälfte: Wer die Lösung nicht findet, kommt nicht mehr heraus.",
    "spukhaus_halle": "Stimmig (Max 157 px, Agent 167, Tür 180). Die Lichterkette mit Opas Nachrichten trägt, der Agent hat drei Fragen und einen Abschied. Der alte Fund W4-K1 (Notizbuch nicht in die Hand nehmbar) ist behoben.",
    "kapitolis": "Ankunft mit Amboss läuft, R10a löst sich beim Betreten, R10b über das Laken. Super-Siegfried ist mit 195 px sehr groß gegen Max (173), als Hüne gezeichnet; sonst stimmig.",
    "fondue_fabrik": "Die Fabrik-Schleife ist bewegt (Deckel klappt, Käse spritzt). Vier Figuren stehen auf 80 px, die roten Türen links sind mit rund 110 px niedriger als die Figuren davor (157 bis 179).",
    "werbespot_set": "R11b bis R11d sind lösbar; der Panel-Bildschirm selbst ist klar bedienbar. Drei Dinge passen nicht zum Text: Es gibt keinen Countdown im Bild, Fledermann steht in der Luft, die Taste liegt nicht unter den Panels. Der Regiestuhl ist so hoch wie Max (R6-GR-03).",
    "empfang": "Die Kette am Aufzug (Untertitel, Band, Code, Pause) fängt jede Reihenfolge mit einer Zeile ab. Größen stimmig (Max 142 px, Wache 153, Dame sitzend 138). Im Bild steht eine Wache, die Texte sprechen von zweien; beim Atmen geht eine helle Naht durch ihr Sakko (R6-AN-304).",
    "kellerarchiv": "Kein Fund. Das Band liegt als großer Prop gut sichtbar und verschwindet beim Nehmen. Max 145 px, Tür 150.",
    "zappmanns_studio": "Der Kampf (R13) verzeiht alles: jede falsche Taste hat eine Antwort, Speichern und Laden mitten im Kampf stimmt. Applaus-Schild und Quotenanzeige reagieren sichtbar. Im entscheidenden Moment verdeckt Max den sitzenden Zappmann, und das Ende der Welt hängt an einem Schritt, den nichts ankündigt.",
    "Ganze Welt und mehrere Räume": "Speichern, Hinweise, Bedienung und Sammelfunde, die keinen einzelnen Raum treffen.",
}

RAUM_FI = [
    ("Dachboden bei Nacht (Übergabe, Rätsel, Auflösung)", [3, 4, 13, 16, 17, 23, 24]),
    ("Treppenhaus", []),
    ("Wohnzimmer (Geburtstag)", [2, 9, 12, 15, 18, 22, 27]),
    ("Supermarkt", [5, 7, 8]),
    ("Abspann und Schluss", [1, 6, 10, 25, 26]),
    ("Ganzes Finale", [11, 14, 19, 20, 21]),
]

URTEIL_FI = {
    "Dachboden bei Nacht (Übergabe, Rätsel, Auflösung)": "Das Rätsel verzeiht jede Reihenfolge, jede Zeile der Fehlversuch-Tabelle kommt im Spiel. Größen stimmen (Max 175 px, Zeldina 183, Roboter 183, Opa 195 weiter vorn; die Maschine ist 1,2-mal so hoch wie Max). Schlecht ist, wo die Gäste erscheinen: vor dem Zapp-O-Mat, auf Max und auf Opas Wanderplatz.",
    "Treppenhaus": "Kein Fund. Max kommt oben mit Skala 0,85 an und ist unten bei 0,91, die Stufen passen dazu.",
    "Wohnzimmer (Geburtstag)": "Die Figuren sind als Familie glaubhaft groß (Max 170 px, Oma 171, Mutter 176, Zeldina 177, Opa 181), aber der Raum ist zu voll: fünf bis sechs Figuren auf 260 px Breite. Hier liegt die eine Sackgasse des Finales (R6-FI-02).",
    "Supermarkt": "Das letzte Bild des Spiels hat den deutlichsten Größenfehler: Max ist höher als die Tür, durch die er gehen soll. Er geht auch nicht hinein.",
    "Abspann und Schluss": "Die fünf Fotos laufen ohne Klick in gutem Tempo (55 s). Danach steht das Bild beim Lied still, und nach dem letzten Satz ist das Fenster weg.",
    "Ganzes Finale": "Timing, Hinweise und Zeilen, die mehrere Räume treffen.",
}


def zeilen(datei: str) -> list[str]:
    return (NOTIZEN / datei).read_text(encoding="utf-8").splitlines()


def zellen(zeile: str) -> list[str]:
    return [z.strip() for z in zeile.strip().strip("|").split(" | ")]


def funde_sieben(datei: str, vorsatz: str) -> dict[str, dict]:
    """Tabellen mit Nr | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag."""
    aus = {}
    for z in zeilen(datei):
        if not z.startswith(f"| {vorsatz}"):
            continue
        c = zellen(z)
        if len(c) != 7:
            raise SystemExit(f"{datei}: unerwartete Spaltenzahl {len(c)} in {c[0]}")
        aus[c[0]] = dict(
            nr=c[0], prio=c[1].strip("*"), kat=c[2], stelle=c[3], text=c[4], beleg=c[5], vorschlag=c[6]
        )
    return aus


def funde_w4b() -> dict[str, dict]:
    """w4b: Nr | Fundstelle | Kategorie | Beschreibung | Beleg | Vorschlag, Priorität aus der Überschrift."""
    aus = {}
    prio = ""
    for z in zeilen("w4b.md"):
        if z.startswith("### Wichtig"):
            prio = "wichtig"
        elif z.startswith("### Kosmetisch"):
            prio = "kosmetisch"
        elif z.startswith("## ") and not z.startswith("## Funde"):
            if aus:
                prio = ""
        if z.startswith("| R6-W4-2") and prio:
            c = zellen(z)
            if len(c) != 6:
                raise SystemExit(f"w4b.md: unerwartete Spaltenzahl {len(c)} in {c[0]}")
            aus[c[0]] = dict(nr=c[0], prio=prio, kat=c[2], stelle=c[1], text=c[3], beleg=c[4], vorschlag=c[5])
    return aus


def abschnitt(datei: str, ueberschrift: str) -> list[str]:
    """Text unter einer Überschrift bis zur nächsten Überschrift gleicher oder höherer Ebene."""
    zl = zeilen(datei)
    for i, z in enumerate(zl):
        if z.strip() == ueberschrift:
            ebene = len(z) - len(z.lstrip("#"))
            aus = []
            for w in zl[i + 1 :]:
                m = re.match(r"^(#+) ", w)
                if m and len(m.group(1)) <= ebene:
                    break
                aus.append(w)
            while aus and not aus[-1].strip():
                aus.pop()
            while aus and not aus[0].strip():
                aus.pop(0)
            return aus
    raise SystemExit(f"{datei}: Überschrift fehlt: {ueberschrift}")


KOPF = "| Nr. | Priorität | Kategorie | Fundstelle | Beschreibung | Beleg | Vorschlag | Nachgeprüft |\n|---|---|---|---|---|---|---|---|"
RANG = {"kritisch": 0, "wichtig": 1, "kosmetisch": 2}


def tabelle(funde: list[dict]) -> list[str]:
    aus = [KOPF]
    for f in sorted(funde, key=lambda f: (RANG[f["prio"]], f["nr"])):
        prio = f["prio"]
        zeige = f"**{prio}**" if prio == "kritisch" else prio
        nach = NACH.get(f["nr"], "nein (Beleg des Teilprüfers)")
        aus.append(
            f"| {f['nr']} | {zeige} | {f['kat']} | {f['stelle']} | {f['text']} | {f['beleg']} | {f['vorschlag']} | {nach} |"
        )
    return aus


def zaehlung(funde) -> str:
    z = {p: sum(1 for f in funde if f["prio"] == p) for p in RANG}
    return f"{z['kritisch']} kritisch, {z['wichtig']} wichtig, {z['kosmetisch']} kosmetisch"


def kapitel_welt4() -> None:
    f = funde_sieben("w4a.md", "R6-W4-1")
    f.update(funde_w4b())
    for nr, p in HOCH.items():
        if nr in f:
            f[nr]["prio"] = p
    vergeben = set()
    t = [
        "# Kapitel 2: Welt 4 je Raum",
        "",
        "Stand `main` f5429588. Gespielt mit der Fernsteuerung (echte Klicks und Tasten, kein Testmodus) in vier Läufen von zwei Prüfern je Hälfte; die kritischen und wichtigen Funde hat der Hauptprüfer danach selbst nachgestellt (Spalte „Nachgeprüft“). Belege: `belege/w4a/` (Funde 101 bis 130), `belege/w4b/` (201 bis 230), `belege/nachpruefung/`. „`verlauf.txt`“ meint das Klickprotokoll des jeweiligen Laufs; die Läufe lagen im Container und sind nicht im Repo, die entscheidenden Abläufe stehen als Text in den Notizen `notizen/w4a.md` und `notizen/w4b.md`.",
        "",
        f"**Funde in Welt 4:** {len(f)} ({zaehlung(f.values())}). Dazu kommen die Text-Funde (Kapitel 5 und 6) und die Animationen (Kapitel 4).",
        "",
        "**Durchspielbar:** ja, auf dem geraden Weg. R1 bis R13 sind mit echten Klicks gelöst, auch nach Neustart und von älteren Ständen aus. Der Tanz (R5b) ist nur in Zeitlupe und über Flimmers Angebot gewonnen.",
        "",
        "## Sackgassen-Proben",
        "",
        "### Erste Hälfte (Testbild bis Friedhof)",
        "",
        *abschnitt("w4a.md", "### Sackgassen-Proben"),
        "",
        "### Zweite Hälfte (Keller bis Zappmann)",
        "",
        *abschnitt("w4b.md", "## Sackgassen-Proben"),
        "",
        "## Funde je Raum",
        "",
    ]
    for raum, nrn in RAUM_W4:
        t += [f"### {raum}", "", URTEIL_W4[raum], ""]
        hier = [f[f"R6-W4-{n}"] for n in nrn]
        vergeben.update(x["nr"] for x in hier)
        if hier:
            t += tabelle(hier) + [""]
    rest = set(f) - vergeben
    if rest:
        raise SystemExit(f"Welt 4: ohne Raum: {sorted(rest)}")
    t += [
        "## Größen in der zweiten Hälfte (Bildpixel)",
        "",
        *abschnitt("w4b.md", "### Größen (Bildpixel, gemessen an den Klickflächen und Fotos)"),
        "",
        "## Gut gelöst",
        "",
        *abschnitt("w4a.md", "## Gut gelöst"),
        *abschnitt("w4b.md", "## Gut gelöst"),
        "",
        "## Nicht geprüft",
        "",
        *abschnitt("w4a.md", "## Nicht geprüft"),
        *abschnitt("w4b.md", "## Nicht geprüft"),
        "",
    ]
    (ZIEL / "02-welt-4.md").write_text("\n".join(t), encoding="utf-8")
    print("02-welt-4.md:", len(f), "Funde,", zaehlung(f.values()))


def kapitel_finale() -> None:
    f = funde_sieben("fi.md", "R6-FI-")
    for nr, p in HOCH.items():
        if nr in f:
            f[nr]["prio"] = p
    vergeben = set()
    t = [
        "# Kapitel 3: Finale und Abspann je Raum",
        "",
        "Stand `main` f5429588. Gespielt mit der Fernsteuerung (echte Klicks und Tasten, kein Testmodus) in vier Läufen; die kritischen und wichtigen Funde hat der Hauptprüfer danach selbst nachgestellt (Spalte „Nachgeprüft“). Zeilenangaben ohne Dateinamen meinen `game/skripte/finale.gd`. Belege: `belege/fi/`, `belege/nachpruefung/`. „gesehen“ heißt im laufenden Spiel unter Linux, „gelesen“ nur im Code.",
        "",
        f"**Funde im Finale:** {len(f)} ({zaehlung(f.values())}). R6-FI-01 hat der Hauptprüfer von wichtig auf kritisch gehoben: Das Spiel endet für jeden Spieler mit einem Programmabbruch, und „Hauptmenü“ beendet es in jedem Raum.",
        "",
        "## Durchspielbarkeit je Variante",
        "",
        *[z for z in abschnitt("fi.md", "## Ergebnis") if z.startswith("|")][:8],
        "",
        "## Lade-Proben",
        "",
        *[z for z in abschnitt("fi.md", "## Ergebnis") if z.startswith("|")][8:],
        "",
        "## Funde je Raum",
        "",
    ]
    for raum, nrn in RAUM_FI:
        t += [f"### {raum}", "", URTEIL_FI[raum], ""]
        hier = [f[f"R6-FI-{n:02d}"] for n in nrn]
        vergeben.update(x["nr"] for x in hier)
        if hier:
            t += tabelle(hier) + [""]
    rest = set(f) - vergeben
    if rest:
        raise SystemExit(f"Finale: ohne Raum: {sorted(rest)}")
    t += [
        "## Größen und Einbau je Raum",
        "",
        *abschnitt("fi.md", "## Größen und Einbau je Raum"),
        "",
        "## Wirkung des Schlusses",
        "",
        *abschnitt("fi.md", "## Wirkung des Schlusses"),
        "",
        "## Gut gelöst",
        "",
        *abschnitt("fi.md", "## Gut gelöst"),
        "",
        "## Nicht geprüft",
        "",
        *abschnitt("fi.md", "## Nicht geprüft"),
        "",
    ]
    (ZIEL / "03-finale-und-abspann.md").write_text("\n".join(t), encoding="utf-8")
    print("03-finale-und-abspann.md:", len(f), "Funde,", zaehlung(f.values()))


def nachtrag(datei: str) -> list[str]:
    """Handgeschriebene Notiz des Hauptprüfers ohne ihre Hauptüberschrift."""
    zeilen = (NOTIZEN / datei).read_text(encoding="utf-8").splitlines()
    while zeilen and (zeilen[0].startswith("# ") or not zeilen[0].strip()):
        zeilen.pop(0)
    return zeilen


def kapitel_text() -> None:
    f = funde_sieben("tx.md", "R6-TX-")
    humor = ["R6-TX-01", "R6-TX-03", "R6-TX-04", "R6-TX-07", "R6-TX-15", "R6-TX-16"]
    klang = [n for n in sorted(f) if n not in humor]
    t = [
        "# Kapitel 5: Humor und Ton (Handlung, Dialoge, Stimmen)",
        "",
        "**Nachtrag 24.12.:** Der Textvorschlag zu R6-TX-01 („putzt sie am Kittel“) hat einen Sachfehler, Opa trägt eine Strickjacke. Die berichtigte Fassung und alle weiteren geänderten Ersatzzeilen stehen in Kapitel 6, Teil 1, Abschnitt G. Die Humanizer-Prüfung aller Zeilen des Spiels steht ebenfalls dort.",
        "",
        "Geprüft am Text: alle 1893 Blasen von Welt 4, Finale und Zwischenspiel 3 in `game/lokalisierung/texte.csv`, Deutsch und Englisch, dazu die Skripte in `docs/skript/`. Zählungen mit `werkzeuge/tx_zaehlen.py`, Abgleich der Aufnahmen mit `werkzeuge/tx_ton.py`. Alles ist vertont; gemeldet ist deshalb nur, was falsch ist oder beim Hören auffällt, und zu jeder Zeile steht, ob eine Neuaufnahme nötig wäre. Gehört wurde nichts (Läufe ohne Tonausgabe). Volle Notiz: `notizen/tx.md`.",
        "",
        "## Handlung",
        "",
        *abschnitt("tx.md", "## A. Handlung"),
        "",
        "## Dialoge",
        "",
        *abschnitt("tx.md", "## B. Dialoge"),
        "",
        "## Ton am Text",
        "",
        *abschnitt("tx.md", "## D. Ton am Text"),
        "",
        "## Funde zu Handlung, Stimme, Doku und Ton",
        "",
        *tabelle([f[n] for n in humor]),
        "",
        "## Gut gelöst",
        "",
        *abschnitt("tx.md", "## Gut gelöst"),
        "",
        "## Nicht geprüft",
        "",
        *abschnitt("tx.md", "## Nicht geprüft"),
        "",
    ]
    (ZIEL / "05-humor-und-ton.md").write_text("\n".join(t), encoding="utf-8")
    t = [
        "# Kapitel 6: KI-Klang",
        "",
        "Dieses Kapitel hat zwei Teile. **Teil 1** ist der Nachtrag vom 24.12.: alle Zeilen des Spiels, geprüft nach dem Humanizer der RAG-Pipeline 2.0. Er gilt. **Teil 2** ist die erste Prüfung vom 23.12. für Welt 4 und Finale mit dem bisherigen Humanizer; sie bleibt zum Vergleich stehen, ihre Fundtabelle (R6-TX) gilt weiter. Wo sich beide widersprechen, gilt Teil 1; die berichtigten Textvorschläge stehen dort in Abschnitt G.",
        "",
        "# Teil 1: Ganzes Spiel nach dem Humanizer der RAG-Pipeline 2.0 (Nachtrag 24.12.)",
        "",
        *nachtrag("hz-gesamt.md"),
        "",
        "# Teil 2: Erste Prüfung vom 23.12., Welt 4 und Finale",
        "",
        "Grundlage wie Kapitel 5. Neue Fassungen sind Vorschläge; lange Zeilen werden nur mit `//` geteilt, nie gekürzt. **U** = nur Text, keine Aufnahme nötig (Erzählzeilen sind nicht vertont). **N** = Neuaufnahme nötig (Sprache in Klammern). Überholt sind hier das Gesamturteil für Welt 4, die Einstufung einzelner Räume und zehn der neuen Fassungen (Teil 1, Abschnitte G und H).",
        "",
        "## Urteil, Zählungen und die schwächsten Zeilen",
        "",
        *abschnitt("tx.md", "## C. KI-Klang"),
        "",
        "## Funde zu KI-Klang, Regiesprache und Lokalisierung",
        "",
        *tabelle([f[n] for n in klang]),
        "",
    ]
    (ZIEL / "06-ki-klang.md").write_text("\n".join(t), encoding="utf-8")
    print("05/06:", len(f), "Funde,", zaehlung(f.values()))


if __name__ == "__main__":
    ZIEL.mkdir(exist_ok=True)
    kapitel_welt4()
    kapitel_finale()
    kapitel_text()
