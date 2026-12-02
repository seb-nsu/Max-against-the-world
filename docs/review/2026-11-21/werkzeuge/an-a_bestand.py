#!/usr/bin/env python3
"""Review 21.11.2026, Prüfer an-a: Bestand aller Figuren-Animationen mit drei Abgleichen (nur lesend).

  (1) Aufruf im Code: Gesten-Tabellen (ZEILE, REDE_MAX, RUHE, WARTEN in game/skripte/gesten_*.gd),
      direkte Aufrufe (Name in Anführungszeichen in game/skripte, game/game, game/oberflaeche) und die
      eingebaute Mechanik (idle, talk, walk, gehen_vorn/-hinten, treppe_walk, Ersatzgänge, springen).
  (2) Vorgabe: Zeile in docs/grafik/gesten-regie.md, Eintrag in docs/grafik/status-alle-shots.md
      (Spalte „Bewegung gebaut“), Regie-Spalte in docs/skript/*.md (über die Zeilen-ID der Tabelle ZEILE).
  (3) umgekehrt: verlangt, aber nicht vorhanden (Statusliste „nicht eingebaut“, Regie-Zeilen mit
      Bewegungswort ohne Geste, Tabellen-Einträge ohne Animation, Sprecher ohne talk, Läufer ohne Gang).

Ausgabe nach belege/an-a/:
  bestand.csv              je Figur und Animation (508 Zeilen)
  regie_ohne_geste.csv     Skriptzeilen mit Bewegungswort in der Regie-Spalte ohne Tabellen-Eintrag
  status_offen.csv         Shot-IDs der Statusliste, die nicht im Spiel sind
  bestand_zusammenfassung.md  Zählungen und Listen für die Notiz
Aufruf: python3 docs/review/2026-11-21/werkzeuge/an-a_bestand.py
"""
import collections
import csv
import importlib.util
import re
from pathlib import Path

_s = importlib.util.spec_from_file_location("ana", Path(__file__).with_name("an-a_gemeinsam.py"))
ana = importlib.util.module_from_spec(_s)
_s.loader.exec_module(ana)

W, SPIEL, ZIEL = ana.W, ana.SPIEL, ana.ZIEL
ZIEL.mkdir(parents=True, exist_ok=True)
FIG = ana.figuren()
ALLE_NAMEN = {n for d in FIG.values() for n in d["animationen"]}
ERSATZ_GAENGE = ["joggen", "kriechen", "laufen", "weggehen", "losrennen", "heureka"]

# Wer läuft im Code (von Hand aus den Fundstellen gelesen; Tempo in px/s bei Größe 1 bzw. wie im Aufruf)
LAEUFER = {
    "max": [("Spielfigur, walk_speed 150 (character_max.tscn:8)", "walk", 150)],
    "pixel": [("Spielfigur/Begleiter, walk_speed 110 (character_pixel.tscn:9)", "walk", 110),
              ("room_taverne.gd:121 laufen_zu 60", "walk", 60)],
    "opa": [("room_dachboden.gd:85 walk_to, walk_speed 55", "walk", 55)],
    "toadi": [("room_dorfplatz.gd:156 Tween 1,3 s, Beine doppelt so schnell", "walk", None)],
    "xxl_ziege": [("room_dorfplatz.gd:275 laufen_zu 90", "gehen", 90)],
    "rotkaeppchen": [("room_dorfplatz.gd:277/279 laufen_zu 90/110", "walk", 100)],
    "minka": [("room_taverne.gd:134/135 laufen_zu 80/110", "walk", 95)],
    "humbert": [("room_taverne.gd:145 laufen_zu 60", "walk", 60)],
    "waldemar": [("dialog_waldemar.gd:32 laufen_zu 90", "walk", 90)],
    "hermes": [("welt_2.gd:419/424/987 _figur_laeuft 125", "joggen", 125)],
    "faehrmann": [("welt_2.gd:550 laufen_zu 45", "walk", 45)],
    "hofkater": [("welt_2.gd:852 laufen_zu 55 (walk = weggehen)", "weggehen", 55)],
    "archimedes_handtuch": [("welt_2.gd:1159 _figur_laeuft 170", "heureka", 170)],
    "schildkroete": [("welt_2.gd:1252 laufen_zu 70", "rennen", 70)],
    "leonidas": [("welt_2.gd:1255 laufen_zu 260", "losrennen", 260)],
    "klon": [("welt_3.gd:2131/2155 laufen_zu 72 × Größe", "walk", 72)],
    "morphaeus": [("welt_3.gd:2196 laufen_zu 80 × Größe", "walk", 80)],
    "schwarze_katze": [("welt_3.gd:516 Tween 55 px/s", "walk", 55)],
}
BEWEGUNGSWORT = re.compile(
    r"Animation|rennt|läuft|geht |geht$|gehen |springt|sprung|klettert|setzt sich|steht auf|dreht|zeigt|hebt|wirft|"
    r"fällt|schwebt|kniet|verbeug|nickt|schüttel|zuckt|winkt|greift|reicht|gibt |fängt|tritt|rollt|fliegt|kriecht|"
    r"hüpft|tanzt|duckt|stolper|humpelt|hinkt|schleicht|wischt|kratzt|gähnt|niest|keucht|taucht|"
    r"öffnet sich|blitzt|flacker|explod|verwandel", re.I)


# Ein Name ohne Figur in der Zeile zählt nur, wenn die Zeile nach einem Aufruf aussieht
AUFRUF_WORT = re.compile(r"geste|anim|play|laufen|_figur_laeuft|_figur_bild|_bildfolge|gang|rede|springen")
# Varianten, die nur als Bildquelle für eine einzelne Folge dienen (welt_3.gd:2384 _figur_bild)
NUR_BILDQUELLE = {"max_ente": {"watscheln"}}


def gd_dateien():
    out = []
    for muster in ("game/skripte/**/*.gd", "game/game/**/*.gd", "game/oberflaeche/**/*.gd"):
        for p in W.glob(muster):
            if "/tests/" in p.as_posix() or p.name.startswith("_") or "prop_background" in p.name:
                continue
            out.append(p)
    return sorted(out)


def tabellen_lesen(dateien):
    """ZEILE/REDE-Einträge und RUHE/WARTEN aus allen Skripten."""
    zeile = collections.defaultdict(list)     # (fig, anim) -> [(zid, art, datei:zeile)]
    zeilen_ids = {}                           # zid -> (fig, anim, art)
    ruhe = collections.defaultdict(list)      # (fig, anim) -> [datei:zeile]
    warten = collections.defaultdict(list)
    tab_zeilen = set()                        # (datei, zeilennr) die zu Tabellen gehören
    kaputt = []
    for p in dateien:
        rel = p.relative_to(W).as_posix()
        zeilen = p.read_text(encoding="utf-8", errors="replace").splitlines()
        block = ""
        for nr, z in enumerate(zeilen, 1):
            m = re.match(r'\s*"((?:P0|W[1-4]|ZS[1-3]|FI|SYS)_[A-Z0-9_]+)":\s*\["([A-Z0-9]+)",\s*"([a-z0-9_]+)",\s*"([a-z_]+)"', z)
            if m:
                zid, kue, anim, art_ = m.groups()
                fig = ana.figur_zu_zeile(zid, kue)
                if not fig:
                    kaputt.append(f"{rel}:{nr} Kürzel {kue} in {zid} unbekannt")
                    fig = kue.lower()
                zeile[(fig, anim)].append((zid, art_, f"{rel}:{nr}"))
                zeilen_ids[zid] = (fig, anim, art_)
                tab_zeilen.add((rel, nr))
                continue
            mb = re.match(r"\s*const (RUHE|WARTEN)\s*:?=\s*\{", z)
            if mb:
                block = mb.group(1)
                if z.rstrip().endswith("{}"):
                    block = ""
                continue
            if block:
                if z.startswith("}"):
                    block = ""
                    continue
                mk = re.match(r'\s*"([a-z0-9_]+)":\s*\[', z)
                if mk:
                    aktuell = mk.group(1)
                if "#" in z:
                    z = z.split("#", 1)[0]
                namen = []
                for g in re.finditer(r'geste = "([a-z0-9_]+)"', z):
                    namen.append(g.group(1))
                for g in re.finditer(r'gesten = \[(.*?)\](?:,|\}|$)', z):
                    namen += re.findall(r'"([a-z0-9_]+)"', g.group(1))
                for n in namen:
                    (ruhe if block == "RUHE" else warten)[(aktuell, n)].append(f"{rel}:{nr}")
                tab_zeilen.add((rel, nr))
    return zeile, zeilen_ids, ruhe, warten, tab_zeilen, kaputt


def direkte_stellen(dateien, tab_zeilen):
    """Animationsname in Anführungszeichen außerhalb der Tabellen: name -> [(datei, nr, text, figuren_in_zeile)]."""
    skript_zu_fig = {ana.skriptname(f): f for f in FIG}
    for ab, d in ana.welten().items():
        for f in d["_figuren"]:
            skript_zu_fig.setdefault(ana.skriptname(f["id"]), f["id"])
    muster = re.compile(r'"(%s)"' % "|".join(sorted(map(re.escape, ALLE_NAMEN), key=len, reverse=True)))
    treffer = collections.defaultdict(list)
    for p in dateien:
        rel = p.relative_to(W).as_posix()
        aus_pfad = ""
        m = re.search(r"/(?:characters|dialogs)/([a-z0-9_]+)/", rel)
        if m:
            aus_pfad = m.group(1).replace("strassenmusiker_w_3", "strassenmusiker_w3")
        zeilen = p.read_text(encoding="utf-8", errors="replace").splitlines()
        for nr, z in enumerate(zeilen, 1):
            if (rel, nr) in tab_zeilen:
                continue
            code = z.split("#", 1)[0] if not z.lstrip().startswith("#") else ""
            if not code.strip():
                continue
            namen = set(muster.findall(code))
            if not namen:
                continue
            # Figuren in dieser und den 6 Zeilen davor (Variablen wie k, m, arc werden kurz vorher gesetzt)
            umfeld = " ".join(zeilen[max(0, nr - 7):nr])
            figs = {aus_pfad} if aus_pfad else set()
            for sn, f in skript_zu_fig.items():
                if re.search(r'(C\.%s\b|"%s")' % (sn, sn), umfeld):
                    figs.add(f)
            if "C.player" in code or "Spiel.max_geste" in code or re.search(r"\bm\.geste|\bmx\.", code):
                figs.add("max")
            for n in namen:
                treffer[n].append((rel, nr, code.strip()[:110], figs))
    return treffer


def regie_tabelle():
    """(fig, anim) aus docs/grafik/gesten-regie.md (erste zwei Spalten der Tabellen)."""
    out = {}
    for nr, z in enumerate(ana.lies("docs/grafik/gesten-regie.md").splitlines(), 1):
        t = [x.strip() for x in z.split("|")]
        if len(t) > 4 and re.fullmatch(r"[a-z0-9_]+", t[1] or "") and re.fullmatch(r"[a-z0-9_]+", t[2] or ""):
            out[(t[1], t[2])] = nr
    return out


def status_liste():
    """Zeilen der Statusliste: id, titel, art, gebaut, im_spiel, offen."""
    out = []
    for nr, z in enumerate(ana.lies("docs/grafik/status-alle-shots.md").splitlines(), 1):
        t = [x.strip() for x in z.split("|")]
        if len(t) >= 8 and re.fullmatch(r"(PF|W[1-4])-[A-Z]+[0-9]+[a-z]?", t[1]):
            out.append(dict(id=t[1], titel=t[2], art=t[3], quelle=t[4], gebaut=t[5], im_spiel=t[6], offen=t[7], zeile=nr))
    return out


def status_zuordnen(status):
    """(fig, anim) -> [Shot-IDs], über die Spalte „Bewegung gebaut“ (fig_anim) oder Namen im Text."""
    out = collections.defaultdict(list)
    ids = sorted(FIG, key=len, reverse=True)
    for s in status:
        text = s["gebaut"] + " " + s["im_spiel"] + " " + s["offen"]
        for wort in re.findall(r"[a-z][a-z0-9_]+", text):
            for f in ids:
                if wort.startswith(f + "_") and wort[len(f) + 1:] in FIG[f]["animationen"]:
                    out[(f, wort[len(f) + 1:])].append(s["id"])
                    break
        for m in re.finditer(r"([a-z0-9_]+): ([a-z0-9_]+)", text):   # „in main: opa: walk (Bein-Rig)“
            if m.group(1) in FIG and m.group(2) in FIG[m.group(1)]["animationen"]:
                out[(m.group(1), m.group(2))].append(s["id"])
    return out


def skript_regie():
    """Zeilen-ID -> (Sprecher, Text, Regie, Datei) aus docs/skript/*.md."""
    out = {}
    for p in sorted((W / "docs/skript").glob("*.md")):
        for z in p.read_text(encoding="utf-8").splitlines():
            t = [x.strip() for x in z.replace("\\_", "_").split("|")]
            if len(t) >= 6 and re.fullmatch(r"(P0|W[1-4]|ZS[1-3]|FI)_[A-Z0-9_]+", t[1]):
                out[t[1]] = (t[2], t[3], t[4], p.name)
    return out


def sprecher_zeilen():
    """Figur-ID -> Zahl der Textzeilen je Abschnitt aus texte.csv."""
    out = collections.defaultdict(collections.Counter)
    unbekannt = collections.Counter()
    with open(SPIEL / "lokalisierung/texte.csv", encoding="utf-8") as f:
        for r in csv.reader(f):
            t = r[0].split("_")
            ab = ana.PRAEFIX.get(t[0])
            if not ab or len(t) < 4:
                continue
            fig = ana.kuerzel().get((ab, t[2]))
            if fig:
                out[fig][ab] += 1
            elif t[2] not in ("NAR", "HINT", "ERS", "WDH", "PLA", "INV", "ABS", "WECH", "ZURU", "FAHR"):
                unbekannt[(ab, t[2])] += 1
    return out, unbekannt


def main():
    dateien = gd_dateien()
    alles_code = "\n".join(p.read_text(encoding="utf-8", errors="replace") for p in dateien)
    zeile, zeilen_ids, ruhe, warten, tab_zeilen, kaputt = tabellen_lesen(dateien)
    direkt = direkte_stellen(dateien, tab_zeilen)
    regie = regie_tabelle()
    status = status_liste()
    status_zu = status_zuordnen(status)
    skript = skript_regie()
    sprecher, unbekannt = sprecher_zeilen()
    familie = collections.defaultdict(set)      # Grundfigur -> alle Bögen
    for f in FIG:
        familie[ana.VARIANTEN.get(f, f)].add(f)
    wer_hat = collections.defaultdict(set)      # anim -> Grundfiguren
    for f, d in FIG.items():
        for n in d["animationen"]:
            wer_hat[n].add(ana.VARIANTEN.get(f, f))

    zeilen_out = []
    for fig in sorted(FIG, key=lambda f: (ana.ABSCHNITTE.index(ana.abschnitt(f)) if ana.abschnitt(f) in ana.ABSCHNITTE else -1, f)):
        d = FIG[fig]
        basis = ana.VARIANTEN.get(fig, fig)
        variante_geladen = fig == basis or re.search(r'"%s"' % fig, alles_code) is not None
        hat = set(d["animationen"])
        walk_ersatz = "" if "walk" in hat else next((e for e in ERSATZ_GAENGE if e in hat), "")
        for name, a in d["animationen"].items():
            schritte = len(ana.folge(a))
            stellen, art_aufruf = [], []
            # Tabellen (auch über die Grundfigur, wenn die Variante geladen ist)
            for schl in ((fig, name), (basis, name)) if fig != basis else ((fig, name),):
                if schl in zeile:
                    e = zeile[schl]
                    arten = collections.Counter(x[1] for x in e)
                    art_aufruf.append("ZEILE %d× (%s)" % (len(e), ", ".join(f"{k} {v}" for k, v in arten.items())))
                    stellen += [x[2] + " " + x[0] for x in e[:3]]
                if schl in ruhe:
                    art_aufruf.append("RUHE")
                    stellen += ruhe[schl][:2]
                if schl in warten:
                    art_aufruf.append("WARTEN")
                    stellen += warten[schl][:2]
            # direkte Aufrufe
            sicher, unsicher = [], []
            for rel, nr, text, figs in direkt.get(name, []):
                if fig in figs or basis in figs:
                    sicher.append(f"{rel}:{nr}")
                elif not figs and wer_hat[name] == {basis} and AUFRUF_WORT.search(text):
                    sicher.append(f"{rel}:{nr}")
                elif not figs and name not in ("idle", "talk", "walk") and AUFRUF_WORT.search(text) \
                        and "ERSATZ_GAENGE" not in text:
                    unsicher.append(f"{rel}:{nr}")
            if sicher:
                art_aufruf.append("Code")
                stellen += sicher[:3]
            # Mechanik
            mech = ""
            if name == "idle":
                mech = "Ruhe (Popochiu)"
            elif name == "talk":
                n = sum(sprecher.get(basis, {}).values())
                mech = f"Reden (Popochiu), {n} Textzeilen" if n else "Reden (Popochiu), aber keine Textzeile mit diesem Sprecher"
            elif name == "walk":
                if "gehen" in hat and "gehen_vorn" not in hat:
                    mech = "wird beim Laden durch „gehen“ ersetzt (cq_figur.gd:318)"
                elif fig in LAEUFER or basis in LAEUFER:
                    mech = "Gang: " + "; ".join(x[0] for x in LAEUFER.get(fig, LAEUFER.get(basis)))
                else:
                    mech = ""
            elif name in ("gehen_vorn", "gehen_hinten") and "walk" in hat:
                mech = "als walk_d/walk_u (cq_figur.gd:308)"
            elif name == "treppe_walk":
                mech = "Treppe über animation_prefix (cq_raum.gd:149)"
            elif name == "gehen" and "walk" in hat and "gehen_vorn" not in hat:
                mech = "ersetzt walk (cq_figur.gd:318)" + ("; " + LAEUFER[fig][0][0] if fig in LAEUFER else "; kein Lauf-Aufruf für diese Figur gefunden")
            elif name == walk_ersatz:
                mech = "Ersatzgang als walk (cq_figur.gd:322)" + ("; " + LAEUFER[fig][0][0] if fig in LAEUFER else "")
            elif name == "springen":
                sp = [f"{r}:{n}" for r, n, t, fg in direkt.get("springen", [])]
                mech = "springen_zu (cq_figur.gd:139)"
            if mech:
                art_aufruf.append("Mechanik")
                stellen.insert(0, mech)
            if name.endswith("_alt"):
                status_txt = "Altfassung (ungenutzt)"
            elif not variante_geladen:
                status_txt = "ungenutzt (Variante lädt kein Skript)"
            elif fig in NUR_BILDQUELLE and name not in NUR_BILDQUELLE[fig]:
                status_txt = "ungenutzt (Variante dient nur als Bildquelle für %s)" % ", ".join(NUR_BILDQUELLE[fig])
            elif art_aufruf:
                status_txt = "genutzt"
            elif unsicher:
                status_txt = "unklar (Name im Code, Figur nicht zuordenbar)"
                stellen += [u + " ?" for u in unsicher[:3]]
            else:
                status_txt = "ungenutzt"
            if name == "walk" and status_txt == "ungenutzt":
                status_txt = "ungenutzt (Figur läuft im Code nie)"
            # Vorgabe
            vorg = []
            for schl in ((fig, name), (basis, name)):
                if schl in regie:
                    vorg.append(f"Gesten-Regie Z. {regie[schl]}")
                    break
            for schl in ((fig, name), (basis, name)):
                if schl in status_zu:
                    vorg.append("Status " + ",".join(sorted(set(status_zu[schl]))[:3]))
                    break
            sk = [zid for zid, art_, _ in zeile.get((fig, name), []) + (zeile.get((basis, name), []) if fig != basis else [])
                  if zid in skript and BEWEGUNGSWORT.search(skript[zid][2])]
            if sk:
                vorg.append("Skript-Regie " + ",".join(sk[:2]))
            if not vorg and ana.abschnitt(fig) == "welt-3" and status_txt == "genutzt":
                vorg.append("Welt 3: Regie verweist auf gesten_welt_3.gd")
            if not vorg and name in ("idle", "talk", "walk"):
                vorg.append("Grundpaket (Stehen, Reden, Gang)")
            zeilen_out.append(dict(
                abschnitt=ana.abschnitt(fig), figur=fig, animation=name, art=ana.art(fig, name, a),
                von=a["von"], bilder=a["bilder"], schritte=schritte, ms=a["ms"],
                dauer_s=round(schritte * a["ms"] / 1000.0, 2), schleife="ja" if a.get("schleife", True) else "nein",
                aufruf_status=status_txt, aufruf_art="; ".join(art_aufruf), fundstellen=" | ".join(stellen[:5]),
                vorgabe="; ".join(vorg) if vorg else "ohne Vorgabe"))

    felder = list(zeilen_out[0].keys())
    with open(ZIEL / "bestand.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=felder)
        w.writeheader()
        w.writerows(zeilen_out)

    # --- (3) verlangt, aber nicht vorhanden -------------------------------------------------------------
    fehl = []
    # Tabellen-Einträge ohne Animation
    for tab, name_tab in ((zeile, "ZEILE"), (ruhe, "RUHE"), (warten, "WARTEN")):
        for (fig, anim), e in tab.items():
            boegen = familie.get(ana.VARIANTEN.get(fig, fig), {fig})
            if not any(anim in FIG[b]["animationen"] for b in boegen if b in FIG):
                ort = e[0][2] if name_tab == "ZEILE" else e[0]
                fehl.append((name_tab, fig, anim, ort, "Eintrag in der Tabelle, aber keine Animation dieses Namens im Bogen"
                             if fig in FIG else "Figur hat keinen Bogen"))
    # Sprecher ohne talk / ohne Bogen
    ohne_mund = []
    for fig, zahl in sorted(sprecher.items()):
        n = sum(zahl.values())
        aktiv = {k: v for k, v in zahl.items() if k not in ("welt-4", "finale")}
        if fig not in FIG:
            if aktiv:
                ohne_mund.append((fig, sum(aktiv.values()), "kein Figurenbogen (Stimme, Ding oder Platzhalter)"))
        elif "talk" not in FIG[fig]["animationen"]:
            ohne_mund.append((fig, n, "Bogen ohne talk"))
    # Läufer ohne Gang
    ohne_gang = []
    for fig, e in LAEUFER.items():
        for ort, anim, tempo in e:
            if fig not in FIG or anim not in FIG[fig]["animationen"]:
                ohne_gang.append((fig, anim, ort))
    # Statusliste
    with open(ZIEL / "status_offen.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["id", "titel", "art", "gebaut", "im_spiel", "offen"])
        offen = [s for s in status if not re.search(r"^eingebaut|^in main|abgedeckt", s["im_spiel"])]
        for s in offen:
            w.writerow([s["id"], s["titel"], s["art"], s["gebaut"][:120], s["im_spiel"][:120], s["offen"][:200]])
    # Regie-Zeilen mit Bewegungswort ohne Geste
    regie_offen = []
    for zid, (spr, text, reg, datei) in skript.items():
        ab = ana.zeilen_abschnitt(zid)
        if ab in ("welt-4", "finale") or not BEWEGUNGSWORT.search(reg):
            continue
        if zid in zeilen_ids:
            continue
        im_code = zid in alles_code
        regie_offen.append((ab, zid, spr, reg[:160], "ID im Code (eigene Szene, Bewegung dort prüfen)" if im_code else "nur Bauplan/Text, keine Geste"))
    with open(ZIEL / "regie_ohne_geste.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["abschnitt", "zeilen_id", "sprecher", "regie", "stand"])
        w.writerows(sorted(regie_offen))

    # --- Zusammenfassung ---------------------------------------------------------------------------------
    z = collections.Counter()
    je_ab = collections.defaultdict(collections.Counter)
    for r in zeilen_out:
        s = r["aufruf_status"].split(" (")[0]
        z[s] += 1
        je_ab[r["abschnitt"]][s] += 1
    aus = ["# Bestand der Figuren-Animationen (erzeugt von an-a_bestand.py)", "",
           f"{len(FIG)} Figurenbögen, {len(zeilen_out)} Animationen. Tabellen: ZEILE {len(zeilen_ids)} Zeilen-IDs, "
           f"RUHE {len(ruhe)} Einträge, WARTEN {len(warten)} Einträge.", "",
           "| Abschnitt | Animationen | genutzt | ungenutzt | Altfassung | unklar |", "| --- | --- | --- | --- | --- | --- |"]
    for ab in ["übergreifend"] + ana.ABSCHNITTE:
        c = je_ab.get(ab)
        if c:
            aus.append(f"| {ab} | {sum(c.values())} | {c['genutzt']} | {c['ungenutzt']} | {c['Altfassung']} | {c['unklar']} |")
    aus.append(f"| **gesamt** | **{len(zeilen_out)}** | {z['genutzt']} | {z['ungenutzt']} | {z['Altfassung']} | {z['unklar']} |")
    aus += ["", "## Ungenutzt (gebaut, kein Aufruf gefunden)", ""]
    for r in zeilen_out:
        if r["aufruf_status"].startswith("ungenutzt") or r["aufruf_status"].startswith("unklar"):
            aus.append(f"- {r['abschnitt']}: {r['figur']} `{r['animation']}` ({r['bilder']} Bilder, {r['dauer_s']} s): {r['aufruf_status']}; {r['vorgabe']}" + (f"; {r['fundstellen']}" if r['fundstellen'] else ""))
    aus += ["", "## Genutzt, aber ohne Vorgabe (weder Gesten-Regie noch Statusliste noch Skript-Regie)", ""]
    for r in zeilen_out:
        if r["aufruf_status"] == "genutzt" and r["vorgabe"] == "ohne Vorgabe":
            aus.append(f"- {r['abschnitt']}: {r['figur']} `{r['animation']}` ({r['aufruf_art']})")
    aus += ["", "## Tabellen-Einträge ohne Animation", ""]
    aus += [f"- {t} {f} `{a}` ({o}): {g}" for t, f, a, o, g in sorted(fehl)] or ["- keine"]
    if kaputt:
        aus += ["", "## Kürzel ohne Figur", ""] + [f"- {k}" for k in kaputt]
    aus += ["", "## Sprecher ohne talk-Animation oder ohne Bogen", ""]
    aus += [f"- {f}: {n} Textzeilen, {g}" for f, n, g in ohne_mund] or ["- keine"]
    if unbekannt:
        aus.append("- Sprecher-Kürzel ohne Figur in den Weltdaten: " + ", ".join(f"{k[0]} {k[1]} ({v})" for k, v in unbekannt.items()))
    aus += ["", "## Läufer ohne Gang-Animation", ""]
    aus += [f"- {f} `{a}`: {o}" for f, a, o in ohne_gang] or ["- keine (alle im Code bewegten Figuren haben die verlangte Folge)"]
    aus += ["", "## Gang im Bogen, aber kein Lauf-Aufruf", ""]
    for r in zeilen_out:
        if r["animation"] == "walk" and r["aufruf_status"].startswith("ungenutzt") :
            aus.append(f"- {r['figur']} ({r['abschnitt']})")
    aus += ["", f"## Statusliste: {len(offen)} Shot-IDs nicht im Spiel (status_offen.csv)", ""]
    for s in offen:
        if s["id"].startswith(("PF", "W1", "W2", "W3")):
            aus.append(f"- {s['id']} {s['titel']} ({s['art']}): {s['im_spiel'][:60]}; {s['offen'][:140]}")
    c = collections.Counter(r[0] + ": " + r[4].split(" (")[0] for r in regie_offen)
    aus += ["", f"## Regie-Spalte mit Bewegungswort ohne Eintrag in ZEILE: {len(regie_offen)} Zeilen (regie_ohne_geste.csv)", ""]
    aus += [f"- {k}: {v}" for k, v in sorted(c.items())]
    (ZIEL / "bestand_zusammenfassung.md").write_text("\n".join(aus) + "\n", encoding="utf-8")
    print("\n".join(aus[:14]))
    print("ungenutzt/unklar:", z["ungenutzt"], z["unklar"], "| Tabellenfehler:", len(fehl), "| Regie offen:", len(regie_offen), "| Status offen:", len(offen))


if __name__ == "__main__":
    main()
