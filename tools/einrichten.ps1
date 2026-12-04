# Entwicklungswerkzeuge für Couch Quest unter Windows einrichten (04.12.2026).
# Aufruf in PowerShell aus dem Repo-Wurzelverzeichnis:
#   powershell -ExecutionPolicy Bypass -File tools\einrichten.ps1 -GodotPfad "C:\Pfad\zu\Godot_v4.7.2-stable_win64_console.exe"
# Mehrfach aufrufbar. Standard ist das Godot aus Spiele-Basis\werkzeuge; fehlt es, wird ein vorhandenes
# GODOT_BIN oder godot im PATH genommen.
# Linux und Cloud: tools/einrichten.sh. Die Addons (GdUnit4, Aseprite Wizard) liegen im Repo und
# brauchen keine Installation.
param([string]$GodotPfad = "E:\Claude\Spiele-Basis\werkzeuge\godot\4.7.2-stable\Godot_v4.7.2-stable_win64_console.exe")
$ErrorActionPreference = "Stop"

Write-Host "== Python-Pakete (Prüfskripte und gdtoolkit)"
$py = if (Get-Command py -ErrorAction SilentlyContinue) { "py" } else { "python" }
& $py -m pip install -q pyyaml numpy pillow scipy -r tools\anforderungen-entwicklung.txt
if ($LASTEXITCODE -ne 0) { throw "pip ist fehlgeschlagen" }

Write-Host "== Godot"
if ($GodotPfad -eq "" -or -not (Test-Path $GodotPfad)) {
    $GodotPfad = ""
    if ($env:GODOT_BIN -and (Test-Path $env:GODOT_BIN)) { $GodotPfad = $env:GODOT_BIN }
    elseif (Get-Command godot -ErrorAction SilentlyContinue) { $GodotPfad = (Get-Command godot).Source }
}
if ($GodotPfad -eq "" -or -not (Test-Path $GodotPfad)) {
    Write-Warning "Godot nicht gefunden. Skript erneut mit -GodotPfad aufrufen (am besten die _console.exe)."
} else {
    [Environment]::SetEnvironmentVariable("GODOT_BIN", $GodotPfad, "User")
    $env:GODOT_BIN = $GodotPfad
    Write-Host "GODOT_BIN = $GodotPfad (für neue Fenster dauerhaft gesetzt)"
    & $GodotPfad --version
}

Write-Host "== Prüfen"
# gd_pruefen.py ruft gdtoolkit über Python auf, gdlint muss also nicht im PATH liegen
& $py -m gdtoolkit.linter --version
Write-Host "Fertig. Weiter mit: $py tools\gd_pruefen.py  und  $py tools\einheitstests.py"
