extends RefCounted
## Gesten des Finales (Aufbau und Arten wie in gesten_einsatz.gd, das diese Tabelle einliest).
## Zugeordnet nach den Regie-Angaben in docs/skript/zwischenspiele-und-finale.md, Abschnitte 4 bis 10.
## Die Bewegungen kommen aus den Posenbögen PF-P01 bis PF-P11 und den Figurenbildern PF-F11 bis PF-F13
## (tools/grafik_finale/gesten_finale.py, Folgen in tools/grafik_finale/gesten_folgen.txt).

const ZEILE := {
	# Heimkehr und Maschine (Abschnitt 4)
	"FI_DACH_OPA_0070": ["MAX", "goldene_fernbedienung", "mit"],   # Max hält die goldene Fernbedienung
	"FI_DACH_NAR_0080": ["OPA", "ei_einsetzen", "vor"],             # legt das Ei feierlich in die Fassung
	"FI_DACH_NAR_0110": ["OPA", "batterie_einlegen", "mit"],        # schiebt die Zelle in die Fernbedienung
	"FI_DACH_OPA_0120": ["OPA", "zuendkapsel_hoch", "mit"],         # hält sie hoch wie ein Schwert
	"FI_DACH_NAR_0190": ["OPA", "fernbedienung_zielen", "mit"],     # richtet die Zündkapsel auf den Empfänger
	# Zeldina kommt (Abschnitt 6; Blatt zeldina_finale)
	"FI_RUF_NAR_0060": ["ZEL", "abstauben", "mit"],                 # klopft sich den Staub ab
	# Riegel und Rätsel (Abschnitte 5 bis 7)
	"FI_RIEG_PIX_0040": ["PIX", "entsetzt", "mit"],
	"FI_RIEG_PIX_0270": ["PIX", "entsetzt", "mit"],
	"FI_RAET_NAR_0030": ["ZEL", "zauberstab_einsetzen", "mit"],     # rammt den Stab in den Riegel, Funken (PF-B06)
	"FI_RAET_OPA_0080": ["OPA", "suchen", "mit"],                   # sucht am Boden nach der Zündkapsel
	"FI_RAET_NAR_0350": ["MAX", "teig_gesicht", "halten_mit", 2.5],  # Teig im Gesicht
	# Auflösung (Abschnitt 8)
	"FI_AUFL_OPA_0100": ["OPA", "klein", "mit"],                    # ganz klein, Goggles rutschen
	"FI_AUFL_OPA_0330": ["OPA", "klein", "mit"],                    # „Ich habe ihn vergessen.“
	"FI_AUFL_NAR_0190": ["ZEL", "decke_ansehen", "halten_mit", 2.5],  # sieht die Decke an
	"FI_AUFL_OMA_0400": ["OMA", "arme_verschraenken", "mit"],       # „Konrad.“ Nur das.
	"FI_AUFL_OMA_0450": ["OMA", "haende_huefte", "mit"],            # „Der Dachboden wäre frei.“
	"FI_AUFL_OMA_0490": ["OMA", "zeigefinger", "mit"],              # zu Max
	"FI_AUFL_NAR_0520": ["OMA", "keks_beissen", "mit"],             # beißt in den Hundekuchen
	"FI_AUFL_OMA_0550": ["OMA", "zeigefinger", "mit"],              # „Alle kommen runter.“
	"FI_AUFL_OMA_0555": ["OMA", "zeigefinger", "mit"],              # dasselbe ohne Modell 08/15
	# Wohnzimmer (Abschnitt 9)
	"FI_WOHN_NAR_0010": ["OMA", "kuchen_schneiden", "mit"],         # Oma schneidet an
	"FI_WOHN_OMA_0020": ["OMA", "gabel", "mit"],                    # probiert
	"FI_WOHN_OMA_0040": ["OMA", "arme_verschraenken", "mit"],       # „Kuchen ohne Milch? Konrad.“
	"FI_WOHN_OMA_0360": ["OMA", "zeigefinger", "mit"],              # „Du nicht, Konrad.“
	"FI_WOHN_ZEL_0370": ["ZEL", "kuchenteller", "mit"],             # Zeldina mit Kuchen
	"FI_WOHN_NAR_0220": ["MUT", "erschrocken", "mit"],              # Tür auf, Schlüssel in der Hand
	"FI_WOHN_NAR_0225": ["MUT", "erschrocken", "mit"],              # dasselbe ohne Modell 08/15
	"FI_WOHN_MUT_0240": ["MUT", "durchatmen", "mit"],               # „Ich frage nicht.“
	"FI_WOHN_MUT_0260": ["MUT", "zettel_hinhalten", "mit"],         # „Papa, das ist deine Einkaufsliste.“
	"FI_WOHN_MUT_0270": ["MUT", "liste_lesen", "mit"],              # liest vor (PF-B05)
	"FI_WOHN_NAR_0280": ["OPA", "zettel_reichen", "halten_mit", 3.0],  # hält das WLAN-Passwort hin
	"FI_WOHN_OPA_0340": ["OPA", "zettel_reichen", "mit"],           # hält den Zettel noch in der Luft
	"FI_WOHN_NAR_0300": ["MAX", "kopf_schuetteln", "mit"],          # nimmt ihn nicht
	"FI_WOHN_OPA_0290": ["OPA", "mehl_lachen", "mit"],
}

const RUHE := {}
const WARTEN := {}
