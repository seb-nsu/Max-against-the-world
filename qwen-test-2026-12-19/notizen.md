# Qwen-Image-Edit-2511 lokal: Test 19.12.2026 (Welt 2, Aufträge 1032, 1024, 1047)

Lokal auf dem Spiele-PC, kostenlos, keine Cloud. Vergleich mit den Gemini-Rohbildern derselben Aufträge in `gemini-roh/`
(Stufe C, 16.12.2026; `runde8/` sind die Schreiber-Nachfassungen derselben Runde).

## Hardware und Fassung

- AMD Radeon RX 7900 XT, 20 GB VRAM, Treiber 32.0.32029.2010; 63 GB RAM. ComfyUI 0.40.0 Portable, PyTorch 2.9.1 + ROCm 7.2.1.
- Modell: Qwen-Image-Edit-2511 als GGUF **Q5_K_M** (unsloth/Qwen-Image-Edit-2511-GGUF, 15,4 GB) über ComfyUI-GGUF (city96).
  Text-Encoder qwen_2.5_vl_7b_fp8_scaled, VAE qwen_image_vae (beide Comfy-Org/Qwen-Image_ComfyUI).
  Lightning-LoRA Qwen-Image-Edit-2511-Lightning-4steps-V1.0-bf16 (lightx2v).
- Lizenzen (auf den Modellseiten abgelesen): GGUF-Repo **Apache 2.0**, Lightning-LoRA **Apache 2.0**, Grundmodell Apache 2.0.
- Graph wie offizielle Vorlage `image_qwen_image_edit_2511.json` (AuraFlow-Shift 3.1, CFGNorm 1, euler/simple,
  `index_timestep_zero`, leerer Negativ-Prompt), nur mit GGUF-Lader. Skript: `werkzeuge\skripte\qwen_edit.py`.
- Eingaben: Zellen vom Stand f3327b31, nächster Nachbar vergrößert (Fächerwedler 4-fach, Ägypter und Schreiber 8-fach),
  mit Magenta auf eine Kontext-Größe aufgefüllt, damit nichts umgerechnet wird: Fächerwedler 1184×880 (Ausschnitt um
  die Figur), Ägypter 672×1568, Schreiber 880×1184. Bild 2 beim Ägypter = fuss_tippen Bild 1 (Zelle 9), beim Schreiber =
  stift_kauen Bild 1 (Zelle 16). Prompts wörtlich in `prompts/`.
- Seeds 101–104 mit Lightning (4 Schritte, CFG 1). Ohne LoRA (40 Schritte, CFG 4) nach Sebastians Wahl nur eine Probe:
  1047c, Seed 104.

## Zeit je Bild

| Fall | Zeit |
| --- | --- |
| Lightning, 1 Eingabebild (Fächerwedler) | **40 s** (12 s je Schritt) |
| Lightning, 2 Eingabebilder (Schreiber) | **50 s** |
| Voll, 40 Schritte, CFG 4, 2 Eingabebilder | **15 min** (22 s je Schritt) |
| erstes Bild nach dem Start (Modelle laden) | +20–30 s |

Wichtig: Diese Zeiten gelten mit `--reserve-vram 7` (ComfyUI lädt das Modell nur teilweise in den VRAM). Ohne den
Schalter lagert Windows still in den geteilten Speicher aus, dann 25–160 s je Schritt. Die Zeiten in den `zeiten.csv`
bis 10:51 sind ohne den Schalter entstanden (88–410 s je Bild), danach mit. Gegenprobe: Fächerwedler 1032b1 Seed 101
mit Schalter 40 s statt 227 s.

## Einschätzung je Bild

Allgemein: Der Pixelstil (harte Kanten, dunkler Umriss, Hauttöne, Kopftuchstreifen) bleibt bei Qwen näher am Spiel als
bei Gemini, das glattere Comic-Bilder liefert. Der Hintergrund ist nicht ganz flach (leichtes Rauschen, beim vollen
Lauf dunkler #db0fd1), also vor dem Freistellen mit Toleranz arbeiten. Kleine Gegenstände (Schreibrohr) werden zu groß.
Bei einfachen Einzeländerungen am Arm ist Qwen brauchbar; Posenbögen und Fußhaltungen gelingen nicht.

**1032 Fächerwedler (Basis 4-fach)**
- a) Posenbogen: alle 4 Seeds unbrauchbar. Figur von vorn statt im Profil, fast doppelt so groß, die vier Arme fast
  gleich, Stange fehlt teils oder hat keine Hand. Stil gut. Gemini war hier klar besser (Profil, Größe, Stange).
- b1) Arm hängt, müde: s101 gut (2 Hände, ferne Hand hält die Stange an der Hüfte; Gesicht älter). s102 dritter Arm hinter
  dem Rücken. s103/s104 beide Arme hängen, Stange ohne Hand.
- b2) schütteln vorn: immer 2 Hände, Stange gehalten, aber Faust statt schlaffer Hand, Grimasse eher wütend. Beste s101/s102.
  s103 Hand in der Hüfte (falsch).
- b3) schütteln hinten: kaum anders als b2. Beste s102 (Hand locker). s101/s103 Hand in der Hüfte.
- b4) Schulter rollen, Seufzer: Schulterbewegung nirgends sichtbar. Beste s102 (Augen zu, Seufzer, Arm locker). s103/s104
  Hand in der Hüfte, s103 Stange ohne Hand.
- Füße, Schurz, Kopftuch, Größe und Lage bleiben in b1–b4 gleich; das Gesicht wird älter und kantiger.

**1024 Ägypter (8-fach)**
- Alle 4 falsch: der vordere Fuß schwebt mit hängenden Zehen in der Luft (Bild 2 wird zu stark übernommen), Zehen nicht am
  Boden. Die Figur wird breiter, dreht etwas zum Betrachter, Gesicht härter. Arme bleiben verschränkt. s101 mit
  Magenta-Schmierflecken. Am wenigsten verändert: s102. Nicht brauchbar.

**1047 Schreiber (8-fach)**
- a) Hand zum Stift hinter dem Ohr: gut gelöst. s101 und s104 sauber (2 Hände, Kopf, Sitz und Beine gleich). s102/s103 am
  Knie scheinbar noch zwei Hände (3 Hände).
- b) Stift vor der Wange: Haltung stimmt, 2 Hände, aber der Stift wird ein langer dicker Stab (wie eine Flöte), s102 grün.
  Am ehesten s101.
- c) Stift kauen: Hand am Mund in 3 von 4, Stift zu dick, Gesicht dreht oft zum Betrachter. Beste s104, dann s102.
  s101 goldener Klumpen an der Hüfte, s103 ganz andere Sitzhaltung.
- c) voll (s104, 40 Schritte): Profil bleibt besser erhalten als mit Lightning, 2 Hände, Stift kürzer (noch zu dick).
  Figur aber etwas größer, Augen runder, Hintergrund dunkler. Für 15 min kein großer Gewinn gegenüber Lightning.
- Gemini (runde8) traf beim Schreiber das dünne Schreibrohr und die Größe besser, ist aber im Stil glatter.

## Fazit

Qwen-Image-Edit-2511 lokal ersetzt Gemini für **einfache Änderungen an einem Körperteil einer Einzelpose** (Arm heben, Hand
zum Ohr/Mund): 40–50 s je Versuch, kostenlos, Stil näher am Spiel; mehrere Seeds nötig, Gegenstände nachzeichnen.
Für **Posenbögen** und **feine Fuß-/Beinhaltungen** reicht es nicht; dort bleibt Gemini (oder Handarbeit). Lightning genügt
zum Sichten; der volle Lauf lohnt die 15 min kaum.
