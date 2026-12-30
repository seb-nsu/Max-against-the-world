class_name CQGestenEinsatz
extends RefCounted
## Wann welche Geste spielt (docs/grafik/gesten-regie.md, Entscheidungen in
## gesten-regie-entscheidungen.md). Nach dem Muster von klang_einsatz.gd hängen die Tabellen
## Bewegungen aus den Figuren-Sheets an Skriptzeilen, Ruhe-Schleifen und zufällige Warte-Gesten,
## ohne dass die Regeln der Welten jeden Aufruf einzeln kennen müssen:
##   ZEILE   Zeilen-ID → [Kürzel der Figur, Bewegung, Art]. Spiel.sagen() ruft zeile() direkt neben
##           Klang.zeilen_klang() auf. Arten:
##             vor         Geste abwarten, dann die Sprechblase
##             vor_frei    wie vor, aber nicht, solange die Figur eine Pose hält (geste_gehalten)
##             vor_rede    erst die Geste, dann ist der 4. Eintrag die Redebewegung des Satzes
##             vor_dann    erst die Geste, danach neue Ruhe-Bewegung (4. Eintrag, mit eigenem Reden), etwa
##                         Rotkäppchen mit dem Klemmbrett
##             mit         Geste und Sprechblase gleichzeitig
##             dann        wie mit, danach neue Ruhe-Bewegung (4. Eintrag)
##             statt_talk  die Bewegung ist die Redebewegung dieses Satzes (CQFigur.rede_geste)
##             bleibt      Geste abwarten und auf dem letzten Bild stehen bleiben, bis die nächste
##                         Geste kommt, die Figur losläuft oder die Szene endet (Max sitzt auf dem Hebel)
##             halten      Schleife so viele Sekunden (4. Eintrag, Standard 2) abwarten, dann der Satz
##             halten_mit  Schleife so viele Sekunden, gleichzeitig mit dem Satz
##             bleibt_mit  wie bleibt, aber gleichzeitig mit dem Satz (Teig im Gesicht)
##             teil        nur Bild a bis b (4. und 5. Eintrag) abwarten und auf b stehen bleiben
##             teil_mit    wie teil, gleichzeitig mit dem Satz
##             am_ende     beginnt so viele Sekunden (4. Eintrag) vor dem Ende der Aufnahme (Moderwort
##                         niest erst auf „HAAATSCHIIII“); ohne Stimme gleich mit dem Satz
##             regel       eigene Regie vor dem Satz (CQW3Kehren.vor_zeile: die Orakel-Oma kommt erst zu den Scherben)
##             vorlauf     beginnt so viele Sekunden (4. Eintrag) vor dem Satz und läuft in ihm weiter
##                         (Max gießt schon, wenn er „Gießen.“ sagt)
##           Die Zeilen-ID kann auch eine Folgeblase sein („W4_WERB_NAR_0160_2“).
##   RUHE    Figur-ID → Liste von {geste, Bedingungen}: Ruhe-Schleife statt idle (CQRaum wendet sie
##           in _zustand_anwenden() an). Die erste passende gilt.
##   WARTEN  Figur-ID → Liste von {gesten, abstand: [min, max] Sekunden, Bedingungen}: zufällige
##           Warte-Gesten, getaktet in CQRaum._process(). Die erste passende gilt.
##           spieler_ruhe: nur, wenn die Figur gerade gesteuert wird und der Spieler so viele
##           Sekunden nichts getan hat (Max ist die Spielfigur).
##           halten: [min, max] Sekunden: Schleife so lange halten statt eines Durchgangs.
## Bedingungen: raum (ID oder Liste), abschnitt, nach (Rätsel gelöst), vor (Rätsel offen),
## schalter (Zustand.ist, etwa W3_HEXENSCHUSS).
## Die Tabellen der Welten stehen in gesten_welt_1.gd bis gesten_welt_3.gd (gleicher Aufbau), damit
## parallel daran gearbeitet werden kann; hier stehen der Prolog, die Zwischenspiele und Max und
## Pixel über alle Welten. Im Testmodus und in übersprungenen Szenen spielt nichts davon
## (CQFigur.gesten_aus()).

## Gesten-Tabellen je Welt. Fehlt eine Datei (Welt 4 kommt aus einem eigenen Zweig), bleibt sie still.
const WELTEN_PFADE := [
	"res://skripte/gesten_welt_1.gd",
	"res://skripte/gesten_welt_2.gd",
	"res://skripte/gesten_welt_3.gd",
	"res://skripte/gesten_welt_4.gd",
	"res://skripte/gesten_finale.gd"
]
static var WELTEN: Array = _welten_laden()


static func _welten_laden() -> Array:
	var out := []
	for p in WELTEN_PFADE:
		if ResourceLoader.exists(p):
			out.append(load(p))
	return out


## Standardabstand der Warte-Gesten in Sekunden
const ABSTAND := [15.0, 45.0]
## Frühestens so viele Sekunden nach dem letzten Satz im Raum
const NACH_SATZ := 4.0

const ZEILE := {
	# Prolog: Opas Auftrag (erklaeren als Redebewegung), Panik, Kopfkratzen
	# 12.12.: nicht mehr sieben Zeilen mit erhobenen Händen; erklaeren nur beim Vorstellen und Aufzählen
	"P0_DACH_OPA_0030": ["OPA", "reden_pose", "statt_talk"],  # dramatisch
	"P0_DACH_OPA_0040": ["OPA", "erklaeren", "statt_talk"],  # zeigt auf den Fernseher
	"P0_DACH_OPA_0070": ["OPA", "erklaeren", "statt_talk"],  # zählt an den Fingern
	"P0_DACH_OPA_0080": ["OPA", "erklaeren", "statt_talk"],  # zählt weiter
	"P0_DACH_OPA_0110": ["OPA", "reden_pose", "statt_talk"],  # Ehrenwort
	"P0_DACH_OPA_0130": ["OPA", "dirigieren", "mit"],  # „Erst die vier Dinge“, Zeigefinger
	"ZS1_DACH_OPA_0100": ["OPA", "erklaeren", "statt_talk"],  # „Für Spezialzwecke“
	"P0_DACH_OPA_0690": ["OPA", "panik", "statt_talk"],  # „Halt! Erst die Tasche!“
	"P0_DACH_OPA_1676": ["OPA", "panik", "statt_talk"],  # „Nicht den Hebel!“
	"P0_DACH_OPA_1140": ["OPA", "panik", "statt_talk"],  # „Nicht am Knopf drehen“
	"P0_DACH_OPA_0610": ["OPA", "kopf_kratzen", "vor"],  # „Ich hab ihn mir aufgeschrieben“
	"P0_DACH_OPA_1364": ["OPA", "kopf_kratzen", "vor"],  # weicht aus
	"P0_DACH_OPA_0155": ["OPA", "kopf_kratzen", "vor"],  # „Oder seit Dienstag“
	"ZS1_DACH_OPA_0160": ["OPA", "erklaeren", "statt_talk"],  # „Nach Frequenz!“
	"ZS1_DACH_OPA_0170": ["OPA", "erklaeren", "statt_talk"],  # 1962
	# Prolog: Max
	"P0_WOHN_MAX_1220": ["MAX", "gaehnen", "vor"],  # „Ohne WLAN vergeht die Zeit langsamer“
	"P0_DACH_MAX_0480": ["MAX", "benutzen", "vor"],  # Antenne auf den Zapp-O-Mat
	"P0_DACH_MAX_0670": ["MAX", "benutzen", "vor"],  # Drehknopf auf Kanal 3
	"P0_DACH_MAX_0285": ["MAX", "hinknien_dose", "vorlauf", 0.9],  # geht in die Hocke, Dose unter Pixels Nase (B9)
	"P0_DACH_MAX_0367": ["MAX", "hinknien_tasse", "mit"],  # geht in die Hocke, Teetasse vor Pixel (B9)
	# Max über alle Welten
	"W1_LUFT_MAX_0570": ["MAX", "kopf_kratzen", "vor"],  # fällt ihm erst jetzt ein
	"W2_DISK_MAX_0210": ["MAX", "zeigen_kurz", "mit"],  # „Du warst es.“
	"W2_DISK_MAX_0230": ["MAX", "zeigen_kurz", "mit"],
	"W2_DISK_MAX_0250": ["MAX", "zeigen_kurz", "mit"],
	"W2_DISK_MAX_0270": ["MAX", "zeigen_kurz", "mit"],
	"W2_NIL_MAX_0400": ["MAX", "zeigen_sprechen", "mit"],  # „Dann nimm halt Pixel als Fahrkarte“
	"FI_DACH_MAX_0050": ["MAX", "zeigen_sprechen", "mit"],
	"FI_AUFL_MAX_0320": ["MAX", "zeigen_sprechen", "mit"],
	"W2_TRAI_MAX_0040": ["MAX", "hinsetzen", "bleibt"],  # setzt sich auf den Hebel
	"W2_TRAI_MAX_0130": ["MAX", "hinsetzen", "bleibt"],
	"W2_KRON_MAX_0040": ["MAX", "benutzen", "vor"],  # Waage und Wanne
	"W2_KRON_MAX_0050": ["MAX", "benutzen", "vor"],
	"W2_KRON_MAX_0070": ["MAX", "benutzen", "vor"],
	"W2_KRON_MAX_0080": ["MAX", "benutzen", "vor"],
	"W2_KRON_MAX_0090": ["MAX", "benutzen", "vor"],
	"W2_GRAB_MAX_0160": ["MAX", "benutzen", "vor"],  # Stein auf den Sockel
	# Pixel über alle Welten
	"W1_ANK_PIX_0040": ["PIX", "schnuppern", "vor"],
	"W2_DISK_PIX_0070": ["PIX", "schnuppern", "vor"],
	"W2_DISK_PIX_0110": ["PIX", "schnuppern", "vor"],
	"W2_DISK_PIX_0150": ["PIX", "schnuppern", "vor"],
	"W2_DISK_PIX_0200": ["PIX", "schnuppern", "vor"],
	"W2_PARA_PIX_0300": ["PIX", "schnuppern", "vor"],
	"W2_THRO_PIX_0040": ["PIX", "schwanz_zucken", "mit"],  # „Schwanz zuckt“
	"W2_TRAI_PIX_0140": ["PIX", "fauchen", "vor"],  # Schwanz gesträubt
	"W2_KRON_PIX_0220": ["PIX", "fauchen", "vor"],
	"W2_DUEL_PIX_0080": ["PIX", "fauchen", "vor"],
	"W1_BRUE_PIX_0410": ["PIX", "fauchen", "vor"],
	# Gebaut, aber bisher nie aufgerufen (Review 17.11., W1-06, W1-19)
	"W1_TURM_PIX_0200": ["PIX", "haare", "mit"],  # Haarspur auf die Kreuzung
	"W1_TURM_PIX_0210": ["PIX", "haare", "mit"],
	"W1_TURM_PIX_0220": ["PIX", "haare", "mit"],
	# Zwischenspiele: Erzählsätze mit Bewegung (Fable-Review R6-FA-19, R6-FA-20)
	"ZS2_DACH_NAR_0090": ["PIX", "niesen", "mit"],  # Staubwolke, Pixel niest
	"ZS3_DACH_NAR_0170": ["OPA", "panik", "mit"],  # Opa verschluckt sich
}

## Max redet mit den Händen nur bei ausgewählten Zeilen (Regel aus der Gesten-Regie, 17.11.2026):
## Ausrufe, Ärger, Staunen, Erklären und die letzte Zeile einer Szene; nicht beim Ansehen. Erzeugt aus
## dem Inhalt der Skriptzeilen; sonst redet Max nur mit Mund und Kopf (talk, Hände in den Taschen).
const REDE_MAX := {
	"P0_WOHN_MAX_0002": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0070": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0175": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0205": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0320": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0340": ["MAX", "talk_hand", "statt_talk"],
	"P0_WOHN_MAX_0365": ["MAX", "talk_hand", "statt_talk"],
	"P0_TREP_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"P0_TREP_MAX_0065": ["MAX", "talk_hand", "statt_talk"],
	"P0_TREP_MAX_0120": ["MAX", "talk_hand", "statt_talk"],
	"P0_TREP_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"P0_TREP_MAX_0165": ["MAX", "talk_hand", "statt_talk"],
	"P0_TREP_MAX_0180": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0020": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0085": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0120": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1310": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1322": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1330": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1350": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1410": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0220": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0285": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0330": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0390": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0430": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0680": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_0870": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1000": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1615": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1630": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1645": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1660": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1675": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1690": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1710": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1725": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1740": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1755": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1820": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1845": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1110": ["MAX", "talk_hand", "statt_talk"],
	"P0_DACH_MAX_1180": ["MAX", "talk_hand", "statt_talk"],
	"P0_INV_MAX_0070": ["MAX", "talk_hand", "statt_talk"],
	"W1_ANK_MAX_0030": ["MAX", "talk_hand", "statt_talk"],
	"W1_ANK_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W1_ANK_MAX_0180": ["MAX", "talk_hand", "statt_talk"],
	"W1_ANK_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_0360": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_0510": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_0541": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_0561": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_0760": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_0820": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_1010": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_1110": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_1160": ["MAX", "talk_hand", "statt_talk"],
	"W1_DORF_MAX_1210": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0020": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0165": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0180": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0205": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0225": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0245": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0260": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0275": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0295": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0315": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0350": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0521": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0550": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0620": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0721": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0750": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0785": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_0920": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_1120": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_1150": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_1230": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_1310": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_1425": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_1500": ["MAX", "talk_hand", "statt_talk"],
	"W1_TAV_MAX_1540": ["MAX", "talk_hand", "statt_talk"],
	"W1_SCHM_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W1_SCHM_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W1_SCHM_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W1_SCHM_MAX_0250": ["MAX", "talk_hand", "statt_talk"],
	"W1_SCHM_MAX_0430": ["MAX", "talk_hand", "statt_talk"],
	"W1_SCHM_MAX_0460": ["MAX", "hochhalten_krug", "mit"],  # „ein ganzer Krug“
	"W1_SCHM_MAX_0490": ["MAX", "talk_hand", "statt_talk"],
	"W1_SCHM_MAX_0720": ["MAX", "talk_hand", "statt_talk"],
	"W1_STAB_MAX_0224": ["MAX", "talk_hand", "statt_talk"],
	"W1_STAB_MAX_0750": ["MAX", "talk_hand", "statt_talk"],
	"W1_STAB_MAX_0770": ["MAX", "talk_hand", "statt_talk"],
	"W1_STAB_MAX_0281": ["MAX", "talk_hand", "statt_talk"],
	"W1_STAB_MAX_0470": ["MAX", "talk_hand", "statt_talk"],
	"W1_STAB_MAX_0600": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0125": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0165": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0185": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0205": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0310": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0341": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0370": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0985": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0401": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0540": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0570": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0630": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0770": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0830": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0880": ["MAX", "talk_hand", "statt_talk"],
	"W1_HOGG_MAX_0946": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0070": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0190": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0221": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_1240": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0261": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0290": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0450": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0650": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0820": ["MAX", "talk_hand", "statt_talk"],
	"W1_BRUE_MAX_0930": ["MAX", "talk_hand", "statt_talk"],
	"W1_WASS_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W1_WASS_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W1_WALD_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W1_WALD_MAX_0250": ["MAX", "talk_hand", "statt_talk"],
	"W1_WALD_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W1_WALD_MAX_0420": ["MAX", "talk_hand", "statt_talk"],
	"W1_WALD_MAX_0450": ["MAX", "talk_hand", "statt_talk"],
	"W1_WALD_MAX_0560": ["MAX", "talk_hand", "statt_talk"],
	"W1_WALD_MAX_0750": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0830": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0850": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0280": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0480": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0870": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0741": ["MAX", "talk_hand", "statt_talk"],
	"W1_LUFT_MAX_0890": ["MAX", "talk_hand", "statt_talk"],
	"W1_BERG_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W1_BERG_MAX_0321": ["MAX", "talk_hand", "statt_talk"],
	"W1_BERG_MAX_0830": ["MAX", "talk_hand", "statt_talk"],
	"W1_BERG_MAX_0570": ["MAX", "talk_hand", "statt_talk"],
	"W1_TURM_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W1_TURM_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W1_TURM_MAX_0240": ["MAX", "talk_hand", "statt_talk"],
	"W1_TURM_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W1_TURM_MAX_0300": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0020": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0310": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0330": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0350": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0370": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0630": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0690": ["MAX", "talk_hand", "statt_talk"],
	"W1_SMAU_MAX_0820": ["MAX", "talk_hand", "statt_talk"],
	"W1_THRO_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W1_THRO_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W1_THRO_MAX_0420": ["MAX", "talk_hand", "statt_talk"],
	"W1_THRO_MAX_0580": ["MAX", "talk_hand", "statt_talk"],
	"W1_WECH_MAX_0100": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0050": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_1010": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0340": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0430": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0470": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0510": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0650": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0760": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_1060": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_1080": ["MAX", "talk_hand", "statt_talk"],
	"W2_NIL_MAX_0950": ["MAX", "talk_hand", "statt_talk"],
	"W2_FAHR_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W2_FAHR_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W2_FAHR_MAX_0120": ["MAX", "talk_hand", "statt_talk"],
	"W2_FAHR_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W2_FAHR_MAX_0200": ["MAX", "talk_hand", "statt_talk"],
	"W2_FAHR_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W2_THRO_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W2_THRO_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W2_THRO_MAX_0280": ["MAX", "talk_hand", "statt_talk"],
	"W2_HIER_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W2_HIER_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W2_HIER_MAX_0080": ["MAX", "talk_hand", "statt_talk"],
	"W2_HIER_MAX_0250": ["MAX", "talk_hand", "statt_talk"],
	"W2_HIER_MAX_0300": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0030": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0130": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0250": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0330": ["MAX", "talk_hand", "statt_talk"],
	"W2_DUEL_MAX_0360": ["MAX", "talk_hand", "statt_talk"],
	"W2_AUDI_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W2_AUDI_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W2_AUDI_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W2_AUDI_MAX_0260": ["MAX", "talk_hand", "statt_talk"],
	"W2_AUDI_MAX_0280": ["MAX", "talk_hand", "statt_talk"],
	"W2_AUDI_MAX_0300": ["MAX", "talk_hand", "statt_talk"],
	"W2_AUDI_MAX_0340": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0180": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0530": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0360": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0450": ["MAX", "talk_hand", "statt_talk"],
	"W2_SPHX_MAX_0130": ["MAX", "talk_hand", "statt_talk"],
	"W2_SPHX_MAX_0590": ["MAX", "talk_hand", "statt_talk"],
	"W2_SPHX_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W2_SPHX_MAX_0570": ["MAX", "talk_hand", "statt_talk"],
	"W2_WERK_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W2_WERK_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W2_WERK_MAX_0530": ["MAX", "talk_hand", "statt_talk"],
	"W2_WERK_MAX_0370": ["MAX", "talk_hand", "statt_talk"],
	"W2_WERK_MAX_0590": ["MAX", "talk_hand", "statt_talk"],
	"W2_WERK_MAX_0470": ["MAX", "talk_hand", "statt_talk"],
	"W2_WERK_MAX_0490": ["MAX", "talk_hand", "statt_talk"],
	"W2_KRON_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W2_KRON_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W2_KRON_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W2_KRON_MAX_0240": ["MAX", "talk_hand", "statt_talk"],
	"W2_KRON_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W2_TRAI_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0190": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0700": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0720": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0370": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0390": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0430": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0570": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0600": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0630": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0600": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0300": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0320": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0360": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0390": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0450": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0540": ["MAX", "talk_hand", "statt_talk"],
	"W2_AGOR_MAX_0590": ["MAX", "talk_hand", "statt_talk"],
	"W2_SAND_MAX_0070": ["MAX", "talk_hand", "statt_talk"],
	"W2_SAND_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W2_SAND_MAX_0300": ["MAX", "talk_hand", "statt_talk"],
	"W2_SAND_MAX_0390": ["MAX", "talk_hand", "statt_talk"],
	"W2_STAD_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W2_STAD_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W2_STAD_MAX_0180": ["MAX", "talk_hand", "statt_talk"],
	"W2_STAD_MAX_0200": ["MAX", "talk_hand", "statt_talk"],
	"W2_STAD_MAX_0290": ["MAX", "talk_hand", "statt_talk"],
	"W2_STAD_MAX_0303": ["MAX", "talk_hand", "statt_talk"],
	"W2_TAG1_MAX_0050": ["MAX", "talk_hand", "statt_talk"],
	"W2_TAG1_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W2_TAG1_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W2_HEBL_MAX_0220": ["MAX", "talk_hand", "statt_talk"],
	"W2_DISK_MAX_0020": ["MAX", "talk_hand", "statt_talk"],
	"W2_DISK_MAX_0080": ["MAX", "talk_hand", "statt_talk"],
	"W2_DISK_MAX_0120": ["MAX", "talk_hand", "statt_talk"],
	"W2_DISK_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W2_DISK_MAX_0165": ["MAX", "talk_hand", "statt_talk"],
	"W2_DISK_MAX_0340": ["MAX", "talk_hand", "statt_talk"],
	"W2_GRAB_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W2_GRAB_MAX_0260": ["MAX", "talk_hand", "statt_talk"],
	"W2_FINA_MAX_0020": ["MAX", "talk_hand", "statt_talk"],
	"W2_FINA_MAX_0080": ["MAX", "talk_hand", "statt_talk"],
	"W2_FINA_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W2_FINA_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W2_RING_MAX_0020": ["MAX", "talk_hand", "statt_talk"],
	"W2_RING_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W2_RING_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W2_RING_MAX_0250": ["MAX", "talk_hand", "statt_talk"],
	"W2_PARA_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W2_PARA_MAX_0360": ["MAX", "talk_hand", "statt_talk"],
	"W3_ANK_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W3_STR_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W3_STR_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W3_STR_MAX_0200": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0630": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0070": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0702": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0220": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0360": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0410": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0440": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0480": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0510": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0550": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0580": ["MAX", "talk_hand", "statt_talk"],
	"W3_NUD_MAX_0620": ["MAX", "talk_hand", "statt_talk"],
	"W3_TEST_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W3_TEST_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W3_TEST_MAX_0130": ["MAX", "talk_hand", "statt_talk"],
	"W3_TEST_MAX_0350": ["MAX", "talk_hand", "statt_talk"],
	"W3_TEST_MAX_0380": ["MAX", "talk_hand", "statt_talk"],
	"W3_APO_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W3_APO_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W3_APO_MAX_0220": ["MAX", "talk_hand", "statt_talk"],
	"W3_APO_MAX_0410": ["MAX", "talk_hand", "statt_talk"],
	"W3_SOFA_MAX_0550": ["MAX", "talk_hand", "statt_talk"],
	"W3_SIM_MAX_0020": ["MAX", "talk_hand", "statt_talk"],
	"W3_SIM_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W3_SIM_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W3_SIM_MAX_0200": ["MAX", "talk_hand", "statt_talk"],
	"W3_SIM_MAX_0240": ["MAX", "talk_hand", "statt_talk"],
	"W3_SIM_MAX_0300": ["MAX", "talk_hand", "statt_talk"],
	"W3_SIM_MAX_0320": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0050": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0070": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0090": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0260": ["MAX", "talk_hand", "statt_talk"],
	"W3_TUER_MAX_0290": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0130": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0240": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0300": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0340": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0590": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0680": ["MAX", "talk_hand", "statt_talk"],
	"W3_KUCH_MAX_0770": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0060": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0100": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0130": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0220": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0250": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0316": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0330": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0420": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0470": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0510": ["MAX", "talk_hand", "statt_talk"],
	"W3_TURM_MAX_0570": ["MAX", "talk_hand", "statt_talk"],
	"W3_TERM_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W3_TERM_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W3_TERM_MAX_0200": ["MAX", "talk_hand", "statt_talk"],
	"W3_TERM_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W3_TERM_MAX_0330": ["MAX", "talk_hand", "statt_talk"],
	"W3_TERM_MAX_0380": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0130": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0190": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0310": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0330": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0350": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0380": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0400": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_1410": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0560": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0590": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0670": ["MAX", "talk_hand", "statt_talk"],
	"W3_BAS_MAX_0700": ["MAX", "talk_hand", "statt_talk"],
	"W3_PIEP_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W3_EING_MAX_0550": ["MAX", "talk_hand", "statt_talk"],
	"W3_SUPP_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W3_KAM1_MAX_0610": ["MAX", "talk_hand", "statt_talk"],
	"W3_KAM2_MAX_0030": ["MAX", "talk_hand", "statt_talk"],
	"W3_KAM2_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W3_KAM3_MAX_0320": ["MAX", "talk_hand", "statt_talk"],
	"W3_KERN_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W3_KERN_MAX_0420": ["MAX", "talk_hand", "statt_talk"],
	"W3_KERN_MAX_0470": ["MAX", "talk_hand", "statt_talk"],
	"W3_KERN_MAX_0580": ["MAX", "talk_hand", "statt_talk"],
	"W4_TEST_MAX_0280": ["MAX", "talk_hand", "statt_talk"],
	"W4_RAU_MAX_0340": ["MAX", "talk_hand", "statt_talk"],
	"W4_GLUE_MAX_0070": ["MAX", "talk_hand", "statt_talk"],
	"W4_GLUE_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W4_FERN_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"W4_FERN_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W4_SIT_MAX_0170": ["MAX", "talk_hand", "statt_talk"],
	"W4_SIT_MAX_0660": ["MAX", "talk_hand", "statt_talk"],
	"W4_SAV_MAX_0140": ["MAX", "talk_hand", "statt_talk"],
	"W4_SAV_MAX_0240": ["MAX", "talk_hand", "statt_talk"],
	"W4_VERH_MAX_0460": ["MAX", "talk_hand", "statt_talk"],
	"W4_FRIE_MAX_0200": ["MAX", "talk_hand", "statt_talk"],
	"W4_FRIE_MAX_0320": ["MAX", "talk_hand", "statt_talk"],
	"W4_KELL_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W4_KELL_MAX_0320": ["MAX", "talk_hand", "statt_talk"],
	"W4_KELL_MAX_0420": ["MAX", "talk_hand", "statt_talk"],
	"W4_HALL_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W4_HALL_MAX_0520": ["MAX", "talk_hand", "statt_talk"],
	"W4_BONU_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W4_BONU_MAX_0320": ["MAX", "talk_hand", "statt_talk"],
	"W4_KAPI_MAX_0660": ["MAX", "talk_hand", "statt_talk"],
	"W4_FABR_MAX_0370": ["MAX", "talk_hand", "statt_talk"],
	"W4_FABR_MAX_0410": ["MAX", "talk_hand", "statt_talk"],
	"W4_WERB_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"W4_WERB_MAX_0490": ["MAX", "talk_hand", "statt_talk"],
	"W4_EMPF_MAX_0190": ["MAX", "talk_hand", "statt_talk"],
	"W4_ARCH_MAX_0130": ["MAX", "talk_hand", "statt_talk"],
	"W4_STUD_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"W4_STUD_MAX_0250": ["MAX", "talk_hand", "statt_talk"],
	"W4_STUD_MAX_0460": ["MAX", "talk_hand", "statt_talk"],
	"W4_STUD_MAX_0570": ["MAX", "talk_hand", "statt_talk"],
	"W4_TAST_MAX_0040": ["MAX", "talk_hand", "statt_talk"],
	"W4_TAST_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"W4_TAST_MAX_0220": ["MAX", "talk_hand", "statt_talk"],
	"ZS1_DACH_MAX_0030": ["MAX", "talk_hand", "statt_talk"],
	"ZS1_DACH_MAX_0150": ["MAX", "talk_hand", "statt_talk"],
	"ZS1_DACH_MAX_0180": ["MAX", "talk_hand", "statt_talk"],
	"ZS1_DACH_MAX_0202": ["MAX", "talk_hand", "statt_talk"],
	"ZS1_DACH_MAX_0400": ["MAX", "talk_hand", "statt_talk"],
	"ZS1_DACH_MAX_0640": ["MAX", "talk_hand", "statt_talk"],
	"ZS2_DACH_MAX_0430": ["MAX", "talk_hand", "statt_talk"],
	"ZS2_DACH_MAX_0630": ["MAX", "talk_hand", "statt_talk"],
	"ZS3_DACH_MAX_0112": ["MAX", "talk_hand", "statt_talk"],
	"FI_DACH_MAX_0280": ["MAX", "talk_hand", "statt_talk"],
	"FI_RUF_MAX_0030": ["MAX", "talk_hand", "statt_talk"],
	"FI_RUF_MAX_0110": ["MAX", "talk_hand", "statt_talk"],
	"FI_RUF_MAX_0160": ["MAX", "talk_hand", "statt_talk"],
	"FI_RUF_MAX_0210": ["MAX", "talk_hand", "statt_talk"],
	"FI_RUF_MAX_0240": ["MAX", "talk_hand", "statt_talk"],
	"FI_RAET_MAX_0230": ["MAX", "talk_hand", "statt_talk"],
	"FI_RAET_MAX_0280": ["MAX", "talk_hand", "statt_talk"],
	"FI_RAET_MAX_0460": ["MAX", "talk_hand", "statt_talk"],
	"FI_AUFL_MAX_0200": ["MAX", "talk_hand", "statt_talk"],
	"FI_AUFL_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"FI_AUFL_MAX_0376": ["MAX", "talk_hand", "statt_talk"],
	"FI_WOHN_MAX_0380": ["MAX", "talk_hand", "statt_talk"],
	# Max hält jemandem etwas hin („Hier. …“): vorher blieben die Hände dabei in den Taschen (30.12.2026)
	"W1_BRUE_MAX_0950": ["MAX", "talk_hand", "statt_talk"],
	"W1_BERG_MAX_0510": ["MAX", "talk_hand", "statt_talk"],
	"W1_THRO_MAX_0280": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0270": ["MAX", "talk_hand", "statt_talk"],
	"W2_KUCH_MAX_0400": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0450": ["MAX", "talk_hand", "statt_talk"],
	"W2_BUER_MAX_0530": ["MAX", "talk_hand", "statt_talk"],
	"W2_SAND_MAX_0330": ["MAX", "talk_hand", "statt_talk"],
	"W2_GRAB_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W3_EING_MAX_0190": ["MAX", "talk_hand", "statt_talk"],
	"W3_EING_MAX_0240": ["MAX", "talk_hand", "statt_talk"],
	"W3_SUPP_MAX_0010": ["MAX", "talk_hand", "statt_talk"],
	"W4_HALL_MAX_0420": ["MAX", "talk_hand", "statt_talk"],
}

const RUHE := {
	"pixel":
	[
		# Zwischenspiel 3 nach der Ankunft: Pixel schläft auf dem Handtuch aus Welt 3 (W3-N-05, offene-punkte W3-10)
		{
			geste = "handtuch_schlafen",
			raum = "dachboden",
			zwischenspiel = 3,
			schalter = "ZS3_ANKUNFT"
		}
	],
}

const WARTEN := {
	# Max ist die Spielfigur: nur, wenn der Spieler eine Weile nichts tut (Zurufe kommen nach 45 s)
	"max":
	[
		# Welt 3 nach dem Hexenschuss: Max hält sich ab und zu den Rücken (Pixel zählt mit, W3_BAS_PIX_1330)
		{
			gesten = ["ruecken_halten"],
			abschnitt = "welt-3",
			schalter = "W3_HEXENSCHUSS",
			abstand = [12.0, 25.0],
			spieler_ruhe = 8.0
		},
		{gesten = ["kopf_kratzen", "gaehnen"], abstand = [15.0, 30.0], spieler_ruhe = 25.0}
	],
	# Pixel im Sitzen (character_pixel.gd, warte_geste_erlaubt)
	"pixel": [{gesten = ["putzen", "schwanz_zucken", "schwanz_zucken"], abstand = [10.0, 25.0]}],
	"opa": [{gesten = ["kopf_kratzen"], raum = "dachboden", abstand = [20.0, 40.0]}],
}


## Hat die Figur die Warte-Geste g (Name) oder alle Schritte der Folge g (Array aus Namen und
## [Name, Sekunden])?
static func folge_da(c: CQFigur, g) -> bool:
	if g is String:
		return c.hat_animation(g)
	for schritt in g:
		if not c.hat_animation(schritt[0] if schritt is Array else schritt):
			return false
	return true


## Eintrag der Tabelle ZEILE (auch aus den Welt-Tabellen), sonst leer.
## Gezeichnete Gesten der Welten gehen vor Max' allgemeiner Redegeste: Vorher verdrängte REDE_MAX
## fünf Weltgesten (heißer Sand, Zombie ins Grab, Fernbedienung schütteln, Fährmann-Münze, Laterne;
## Codex-Tiefenreview 05.12.).
static func zeilen_eintrag(id: String) -> Array:
	if ZEILE.has(id):
		return ZEILE[id]
	for w in WELTEN:
		if w.ZEILE.has(id):
			return w.ZEILE[id]
	if REDE_MAX.has(id):
		return REDE_MAX[id]
	return []


static func hat_zeile(id: String) -> bool:
	return not zeilen_eintrag(id).is_empty()


## Zweite Figur, die zur selben Zeile gleichzeitig eine Geste spielt (Art immer „mit“ oder
## „halten_mit“), etwa Pixels entsetztes Gesicht neben Omas Hundekuchen (R6-FA-22).
const ZEILE_DAZU := {
	"FI_AUFL_NAR_0520": ["PIX", "entsetzt", "halten_mit", 2.5],
	"W2_NIL_PIX_0500": ["FAE", "dose_halten", "halten_mit", 0.45],  # bis Max nach der Dose greift
	"W3_TEST_DEC_0310": ["MAX", "hand_hinhalten", "nach", 1.1],  # „Hand her.“: Der Stempel trifft seine Hand
}

## Geste nur mit diesem Gegenstand im Inventar (Zeile → Gegenstand-ID)
const NUR_MIT := {"W3_ANK_MAX_0100": "handy"}


## Mit dem Beginn einer Skriptzeile (Spiel.sagen): Geste vor, mit oder statt der Redebewegung.
static func zeile(id: String) -> void:
	var e := zeilen_eintrag(id)
	if e.is_empty() or CQFigur.gesten_aus():
		return
	if ZEILE_DAZU.has(id):
		_dazu(ZEILE_DAZU[id])
	# Prüffund 88: Gesten mit einem Gegenstand nur, wenn Max ihn wirklich hat
	if NUR_MIT.has(id) and not I.is_item_in_inventory(Bauplan.gegenstand_script_name(NUR_MIT[id])):
		return
	# Bewegt sich bei Max' Satz eine andere Figur (Fährmann prüft die Münze), redet Max trotzdem
	# mit der Hand, wenn die Zeile dafür ausgewählt ist.
	if String(e[0]) != "MAX" and REDE_MAX.has(id):
		var m = Spiel.figur("MAX")
		if m is CQFigur and m.is_inside_tree() and m.hat_animation(REDE_MAX[id][1]):
			m.rede_geste(REDE_MAX[id][1])
	var c = Spiel.figur(e[0])
	if not c is CQFigur or not c.is_inside_tree() or not c.hat_animation(e[1]):
		return
	if c.sitzt_im_bad() and not String(e[1]).begins_with("bad_"):
		return  # Waldemar blättert sein Regelbuch nur im Stehen
	match e[2]:
		"vor":
			await c.geste(e[1])
		"vor_frei":  # wie „vor“, aber nicht, solange die Figur eine Pose hält (Max sitzt noch in der Pfütze)
			if not c.geste_gehalten:
				await c.geste(e[1])
		"vor_rede":  # erst die Geste, dann redet sie in der Bewegung e[3] (Fährmann mit der Dose)
			await c.geste(e[1])
			c.rede_geste(e[3])
		"vor_dann":
			await c.geste(e[1], true, e[3])
		"mit":
			c.geste(e[1], false)
		"statt_talk":
			c.rede_geste(e[1])
		"bleibt":
			await c.geste(e[1], true, CQFigur.GESTE_HALTEN)
		"halten":
			await c.geste_halten(e[1], float(e[3]) if e.size() > 3 else 2.0)
		"halten_mit":
			c.geste_halten(e[1], float(e[3]) if e.size() > 3 else 2.0, false)
		"bleibt_mit":
			c.geste(e[1], false, CQFigur.GESTE_HALTEN)
		"teil":
			await c.geste(e[1], true, CQFigur.GESTE_HALTEN, int(e[3]), int(e[4]))
		"teil_mit":
			c.geste(e[1], false, CQFigur.GESTE_HALTEN, int(e[3]), int(e[4]))
		"am_ende":
			_am_ende(c, e[1], id, float(e[3]), e[4] if e.size() > 4 else "")
		"vorlauf":
			await _vorlauf(c, e[1], float(e[3]))
		"nach":
			_nach(c, e[1], float(e[3]))
		"dann":
			c.geste(e[1], false, e[3])
		"regel":
			await CQW3Kehren.vor_zeile(id)


## Geste auf ein Wort am Satzende: wartet neben dem Satz her, bis die Aufnahme nur noch vorlauf Sekunden hat.
static func _am_ende(c: CQFigur, anim: String, id: String, vorlauf: float, danach := "") -> void:
	if not Klang.hat_stimme(id):
		c.geste(anim, false, danach)
		return
	var lief := false
	while is_instance_valid(c) and c.is_inside_tree() and not CQFigur.gesten_aus():
		await Klang.get_tree().process_frame
		var rest := Klang.stimme_rest(id)
		if rest <= vorlauf:
			c.geste(anim, false, danach)
			return
		if lief and is_inf(rest):
			return  # weitergeklickt
		lief = not is_inf(rest)


## Geste erst einige Sekunden nach dem Satzanfang (Erzählzeilen haben keine Aufnahme, darum kein am_ende).
static func _nach(c: CQFigur, anim: String, sekunden: float) -> void:
	var stand := Spiel.protokoll.size()
	await Klang.get_tree().create_timer(sekunden).timeout
	# höchstens diese eine Blase dazu: weggeklickt heißt auch keine verspätete Geste
	if is_instance_valid(c) and c.is_inside_tree() and Spiel.protokoll.size() <= stand + 1:
		c.geste(anim, false)


## Beginnt die Geste und wartet nur den Anfang ab; der Rest läuft neben dem Satz her.
static func _vorlauf(c: CQFigur, anim: String, sekunden: float) -> void:
	c.geste(anim, false)
	var zeit := 0.0
	while zeit < sekunden and is_instance_valid(c) and c.geste_laeuft and not CQFigur.gesten_aus():
		await Klang.get_tree().process_frame
		zeit += Klang.get_process_delta_time()


## Geste der zweiten Figur einer Zeile, ohne zu warten.
static func _dazu(e: Array) -> void:
	var c = Spiel.figur(e[0])
	if not c is CQFigur or not c.is_inside_tree() or not c.hat_animation(e[1]):
		return
	if e[2] == "halten_mit":
		c.geste_halten(e[1], float(e[3]) if e.size() > 3 else 2.0, false)
	elif e[2] == "nach":
		_nach(c, e[1], float(e[3]))
	else:
		c.geste(e[1], false)


## Ruhe-Schleife dieser Figur im Raum, sonst "".
static func ruhe_fuer(figur_id: String, raum: String) -> String:
	for e in _liste("RUHE", figur_id):
		if passt(e, raum):
			return e.geste
	return ""


## Warte-Gesten dieser Figur im Raum ({gesten, abstand …}), sonst leer.
static func warten_fuer(figur_id: String, raum: String) -> Dictionary:
	for e in _liste("WARTEN", figur_id):
		if passt(e, raum):
			return e
	return {}


static func _liste(tabelle: String, figur_id: String) -> Array:
	var out: Array = []
	var eigene: Dictionary = RUHE if tabelle == "RUHE" else WARTEN
	out.append_array(eigene.get(figur_id, []))
	for w in WELTEN:
		var t: Dictionary = w.RUHE if tabelle == "RUHE" else w.WARTEN
		out.append_array(t.get(figur_id, []))
	return out


static func passt(e: Dictionary, raum: String) -> bool:
	if e.has("raum"):
		var r = e.raum
		if (r is String and r != raum) or (r is Array and not raum in r):
			return false
	if e.has("abschnitt") and e.abschnitt != Zustand.abschnitt:
		return false
	if e.has("nach") and not Zustand.geloest(e.nach):
		return false
	if e.has("vor") and Zustand.geloest(e.vor):
		return false
	if e.has("schalter") and not Zustand.ist(e.schalter):
		return false
	if e.has("zwischenspiel") and int(Zustand.wert("ZWISCHENSPIEL", 0)) != int(e.zwischenspiel):
		return false
	return true
