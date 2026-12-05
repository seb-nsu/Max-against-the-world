#!/usr/bin/env bash
# Entwicklungswerkzeuge für Couch Quest in der Cloud oder unter Linux einrichten (04.12.2026).
# Aufruf aus dem Repo-Wurzelverzeichnis:  bash tools/einrichten.sh
# Mehrfach aufrufbar: Was schon da ist, wird übersprungen. Windows: tools/einrichten.ps1.
# Danach: python3 tools/alles_pruefen.py, python3 tools/gd_pruefen.py, python3 tools/einheitstests.py
set -euo pipefail
GODOT_VERSION="${GODOT_VERSION:-4.7.2}"
ZIEL="${HOME}/.local/bin"

echo "== Python-Pakete (Prüfskripte und gdtoolkit)"
python3 -m pip install -q pyyaml numpy pillow scipy -r tools/anforderungen-entwicklung.txt

echo "== Godot ${GODOT_VERSION}"
if command -v godot >/dev/null && godot --version | grep -q "^${GODOT_VERSION}"; then
  echo "schon vorhanden: $(command -v godot)"
else
  mkdir -p "$ZIEL"
  tmp="$(mktemp -d)"
  curl -sSL -o "$tmp/godot.zip" \
    "https://github.com/godotengine/godot/releases/download/${GODOT_VERSION}-stable/Godot_v${GODOT_VERSION}-stable_linux.x86_64.zip"
  unzip -q "$tmp/godot.zip" -d "$tmp"
  mv "$tmp/Godot_v${GODOT_VERSION}-stable_linux.x86_64" "$ZIEL/godot"
  rm -rf "$tmp"
  echo "installiert: $ZIEL/godot (liegt $ZIEL nicht im PATH, GODOT_BIN=$ZIEL/godot setzen)"
fi
GODOT="$(command -v godot || echo "$ZIEL/godot")"

echo "== Erster Import (zweimal, der erste meldet harmlose Fehler)"
if [ ! -d game/.godot ]; then
  "$GODOT" --headless --path game --import >/dev/null 2>&1 || true
  "$GODOT" --headless --path game --import >/dev/null 2>&1 || true
fi
echo "fertig: gdlint $(gdlint --version | cut -d' ' -f2), $("$GODOT" --version)"
