# Abgelöste Ambiente-Streifen

Diese 25 Streifen aus `game/grafik/ambiente/` sind durch eine `_v02`-Fassung ersetzt und werden von keinem Skript, keiner Szene und keiner Datendatei mehr geladen (Review 21.11., R5-AN-16; Prüfung mit `grep -w` über `game/` und `tools/`). Sie liegen hier außerhalb des Godot-Projekts, damit sie nicht mit exportiert werden, bleiben aber im Repo als Vorlage. Zurückholen: Datei nach `game/grafik/ambiente/` verschieben, Godot legt die `.import`-Datei neu an.
