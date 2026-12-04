# Sicherung der Grafik-Originale (AP-00, Review 21.11., WF-15; Ziel von Sebastian am 2.12.2026).
# Kopiert E:\Claude\Spiele-Basis\assets\max (bis 4.12.2026: E:\Game Engine\Grafiken) nach E:\Claude\Backup\Grafiken. Neue und geänderte Dateien werden
# übernommen, im Ziel wird nie etwas gelöscht (kein /MIR, kein /PURGE): auch versehentlich gelöschte
# Originale bleiben in der Sicherung. Protokoll: E:\Claude\Backup\sicherung.log
#
# Einmal von Hand:   powershell -ExecutionPolicy Bypass -File tools\sicherung\originale_sichern.ps1
# Täglich um 13 Uhr (einmal in einer Eingabeaufforderung ausführen):
#   schtasks /Create /SC DAILY /ST 13:00 /TN "Couch Quest Sicherung" /TR "powershell -ExecutionPolicy Bypass -File \"E:\Claude\Spiele-Basis\projekte\max-against-the-world\tools\sicherung\originale_sichern.ps1\""
#
# Achtung: Quelle und Ziel liegen auf derselben Platte E:. Gegen einen Plattenausfall hilft das nicht;
# dafür später $Ziel auf eine zweite Platte stellen oder den Drive-Spiegel aus Spiele-Basis\werkzeuge
# nutzen (nur auf Sebastians Anweisung).
$Quelle = "E:\Claude\Spiele-Basis\assets\max"
$Ziel   = "E:\Claude\Backup\Grafiken"
$Log    = "E:\Claude\Backup\sicherung.log"
New-Item -ItemType Directory -Force -Path $Ziel | Out-Null
robocopy $Quelle $Ziel /E /XO /R:1 /W:2 /NP /NFL /NDL /LOG+:$Log | Out-Null
$code = $LASTEXITCODE
Add-Content -Path $Log -Value ("{0}  robocopy-Code {1} (0-7 = in Ordnung)" -f (Get-Date -Format s), $code)
if ($code -ge 8) { exit 1 } else { exit 0 }
