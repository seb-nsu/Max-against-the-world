"""Setzt den am Ausgabelimit abgeschnittenen Durchgang C fort (gleicher Inhalt, abgeschnittene Antwort als Modellzug)."""
import datetime, sys
sys.argv = ["x", "laufen"]
import pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent))
import gemini_lauf as g
from google.genai import types
if g.bisher() + g.HOECHST_JE_ANFRAGE > g.BUDGET: raise SystemExit("Budget reicht nicht")
alt = (g.aus / "durchgang_C.md").read_text(encoding="utf-8")
zeilen = alt.rstrip().splitlines()
while zeilen and not zeilen[-1].rstrip().endswith("|"): zeilen.pop()
alt = "\n".join(zeilen)
p, _ = g.teile("C")
client = g.genai.Client(api_key=g.schluessel())
r = client.models.generate_content(model=g.MODELL, config=g.konfig(), contents=[
    types.Content(role="user", parts=p),
    types.Content(role="model", parts=[types.Part.from_text(text=alt)]),
    types.Content(role="user", parts=[types.Part.from_text(text="Deine Antwort wurde am Ausgabelimit abgeschnitten. Mach direkt nach der letzten vollständigen Tabellenzeile weiter, ohne Wiederholung und ohne neue Kopfzeile: restliche Abweichungen, dann Lücken. Denk knapp.")])])
u = r.usage_metadata
ein, a = u.prompt_token_count or 0, (u.candidates_token_count or 0) + (u.thoughts_token_count or 0)
k = ein / 1e6 * g.PREIS_EIN + a / 1e6 * g.PREIS_AUS
(g.aus / "durchgang_C.md").write_text(alt + "\n" + (r.text or ""), encoding="utf-8")
g.protokoll(f"{datetime.datetime.now():%Y-%m-%d %H:%M};C-Fortsetzung;{g.MODELL};{ein};{a};{k:.3f};{r.candidates[0].finish_reason};")
print(ein, a, round(k, 2), r.candidates[0].finish_reason, "Summe", round(g.bisher(), 2))
