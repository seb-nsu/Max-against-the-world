"""API-Lauf Auftrag 8: Gemini 4 Neon prüft die Animationsbefunde, Durchgang für Durchgang.

Aufruf:
  py -I gemini_lauf.py zaehlen            nur Tokens zählen (kostenlos), Kosten schätzen
  py -I gemini_lauf.py laufen [A B ...]   Durchgänge schicken (Standard: alle, danach Schlussurteil)

Jeder Durchgang ist eine eigene Anfrage mit Auftrag, Lesehilfe, den Zeilen der Animationstabelle,
den Bögen und der Fundtabelle. Fertige Durchgänge (antworten/durchgang_X.md) werden übersprungen.
Am Ende bekommt Gemini alle Antworten und schreibt das Schlussurteil.
Der Schlüssel kommt aus GEMINI_API_KEY oder aus dem gemini-bild-Eintrag in ~/.claude.json."""
import csv, io, json, os, pathlib, sys, time, datetime
from google import genai
from google.genai import types

MODELL = "gemini-4-neon"
PREIS_EIN, PREIS_AUS = 3.00, 15.00  # $ je Million Tokens (Ausgabe inkl. Denken)
BUDGET = 10.00  # $ Obergrenze für den ganzen Lauf (vom Besitzer freigegeben am 12.12.2026)
HOECHST_JE_ANFRAGE = 150_000 / 1e6 * PREIS_EIN + 65_536 / 1e6 * PREIS_AUS  # schlimmster Fall einer Anfrage
hier = pathlib.Path(__file__).parent
paket = hier.parent / "pruefpaket"
aus = hier / "antworten"
DG = {"A": ("prolog", None), "B": ("welt-1", None), "C": ("welt-2", None), "D": ("welt-3", None),
      "E1": ("welt-4", "E1"), "E2": ("welt-4", "E2"), "F": ("finale", None)}


def schluessel():
    k = os.environ.get("GEMINI_API_KEY")
    if not k:
        d = json.load(open(pathlib.Path.home() / ".claude.json", encoding="utf-8"))
        k = d["mcpServers"]["gemini-bild"]["env"]["GEMINI_API_KEY"]
    return k


def auftrag():
    t = (hier / "8_gegenpruefung_animationen.md").read_text(encoding="utf-8")
    t = t.split("\n---\n", 1)[1].strip()
    t += ("\n\n## Hinweis zu diesem Lauf\n\nDu bekommst jeden Durchgang als eigene Anfrage mit allen Bögen dieses "
          "Abschnitts. Schreib die vollständige Ausgabe für genau diesen Durchgang. Hör nicht mittendrin auf; "
          "die Antwort darf lang werden.")
    return t


def tabelle_csv(abschnitt):
    zeilen = list(csv.reader(open(paket / "6_animationen" / "animationen_tabelle.csv", encoding="utf-8")))
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(zeilen[0])
    w.writerows(z for z in zeilen[1:] if z[1] == abschnitt)
    return buf.getvalue()


def teile(dg):
    abschnitt, _ = DG[dg]
    fund = (hier / f"durchgang_{dg}_{abschnitt}.csv").read_text(encoding="utf-8-sig")
    namen = {r.split(";")[2].strip('"').split(" · ")[0] for r in fund.splitlines()[1:]}
    ordner = paket / "6_animationen" / "boegen" / abschnitt
    bilder = sorted(ordner.glob("*.png"))
    if dg in ("E1", "E2"):  # Welt 4 alphabetisch geteilt, wie im Auftrag
        bilder = bilder[:len(bilder) // 2] if dg == "E1" else bilder[len(bilder) // 2:]
    p = [types.Part.from_text(text="Lesehilfe: Auftrag 6, der ursprüngliche Prüfauftrag mit den zehn Prüfpunkten.\n\n"
                              + (paket / "0_prompts" / "6_animationen.md").read_text(encoding="utf-8").split("\n---\n", 1)[1]),
         types.Part.from_text(text=f"Animationstabelle für {abschnitt} (Auszug aus animationen_tabelle.csv):\n\n" + tabelle_csv(abschnitt))]
    for b in bilder:
        p.append(types.Part.from_text(text=f"Bogen {b.name}:"))
        p.append(types.Part.from_bytes(data=b.read_bytes(), mime_type="image/png"))
    p.append(types.Part.from_text(text=f"Durchgang {dg}: Fundtabelle durchgang_{dg}_{abschnitt}.csv\n\n{fund}"))
    return p, bilder


def konfig():
    return types.GenerateContentConfig(system_instruction=auftrag(), max_output_tokens=65536,
                                       media_resolution=types.MediaResolution.MEDIA_RESOLUTION_HIGH)


def protokoll(zeile):
    with open(aus / "protokoll.csv", "a", encoding="utf-8") as f:
        f.write(zeile + "\n")


def bisher():
    f = aus / "protokoll.csv"
    if not f.exists():
        return 0.0
    return sum(float(z.split(";")[5]) for z in f.read_text(encoding="utf-8").splitlines() if z.count(";") >= 5)


def budget_ok(was):
    b = bisher()
    if b + HOECHST_JE_ANFRAGE > BUDGET:
        print(f"STOPP vor {was}: bisher {b:.2f} $, schlimmster Fall der nächsten Anfrage {HOECHST_JE_ANFRAGE:.2f} $, Budget {BUDGET:.2f} $")
        return False
    return True


def main():
    modus = sys.argv[1] if len(sys.argv) > 1 else "zaehlen"
    wahl = sys.argv[2:] or list(DG)
    client = genai.Client(api_key=schluessel())
    aus.mkdir(exist_ok=True)
    if modus == "zaehlen":
        summe = 0
        for dg in wahl:
            p, bilder = teile(dg)
            n = client.models.count_tokens(model=MODELL, contents=[types.Content(
                role="user", parts=[types.Part.from_text(text=auftrag())] + p)]).total_tokens
            summe += n
            print(f"{dg}: {len(bilder)} Bögen, {n} Eingabe-Tokens")
        print(f"Summe Eingabe {summe} Tokens = {summe / 1e6 * PREIS_EIN:.2f} $")
        return
    for dg in wahl:
        ziel = aus / f"durchgang_{dg}.md"
        if ziel.exists() and ziel.stat().st_size > 2000:
            print(dg, "schon fertig"); continue
        if not budget_ok(dg):
            return
        p, bilder = teile(dg)
        for versuch in range(3):
            try:
                t0 = time.time()
                r = client.models.generate_content(model=MODELL, contents=[types.Content(role="user", parts=p)],
                                                   config=konfig())
                break
            except Exception as e:
                print(dg, "Fehler", type(e).__name__, str(e)[:300]); time.sleep(30 * (versuch + 1))
        else:
            raise SystemExit(f"{dg} dreimal fehlgeschlagen")
        u = r.usage_metadata
        ein, aus_t = u.prompt_token_count or 0, (u.candidates_token_count or 0) + (u.thoughts_token_count or 0)
        kosten = ein / 1e6 * PREIS_EIN + aus_t / 1e6 * PREIS_AUS
        grund = r.candidates[0].finish_reason if r.candidates else "?"
        ziel.write_text(r.text or "", encoding="utf-8")
        protokoll(f"{datetime.datetime.now():%Y-%m-%d %H:%M};{dg};{MODELL};{ein};{aus_t};{kosten:.3f};{grund};{time.time() - t0:.0f}s")
        print(f"{dg}: {ein} ein, {aus_t} aus, {kosten:.2f} $, Ende {grund}")
    if "laufen" == modus and set(DG) <= {p.stem.split("_")[1] for p in aus.glob("durchgang_*.md")} \
            and not (aus / "schlussurteil.md").exists() and budget_ok("Schlussurteil"):
        alle = "\n\n".join(f"# Durchgang {dg}\n\n" + (aus / f"durchgang_{dg}.md").read_text(encoding="utf-8") for dg in DG)
        frage = ("Hier sind deine Antworten zu allen Durchgängen A bis F. Schreib jetzt nur das Schlussurteil "
                 "nach den Regeln im Auftrag (höchstens 8 Sätze, dazu die zehn Korrekturen vor der Demo und die "
                 "vor dem Release, je mit Nr).\n\n" + alle)
        r = client.models.generate_content(model=MODELL, contents=frage, config=konfig())
        u = r.usage_metadata
        ein, aus_t = u.prompt_token_count or 0, (u.candidates_token_count or 0) + (u.thoughts_token_count or 0)
        (aus / "schlussurteil.md").write_text(r.text or "", encoding="utf-8")
        protokoll(f"{datetime.datetime.now():%Y-%m-%d %H:%M};Schluss;{MODELL};{ein};{aus_t};"
                  f"{ein / 1e6 * PREIS_EIN + aus_t / 1e6 * PREIS_AUS:.3f};;")
        print("Schlussurteil geschrieben")


if __name__ == "__main__":
    main()
