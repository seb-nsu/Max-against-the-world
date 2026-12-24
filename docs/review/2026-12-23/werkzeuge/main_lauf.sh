#!/bin/bash
repo=/home/user/Max-against-the-world
cd /home/user/wt/b && git checkout -q --detach origin/main && timeout 1200 /root/.local/bin/godot --headless --path game --import >/dev/null 2>&1
python3 $repo/docs/review/2026-12-23/werkzeuge/pr_pruefblatt.py main:welt-4 /home/user/wt/b /home/user/pr-pruef/main-welt-4 --ohne $repo/docs/review/2026-12-23/notizen/pr-ersetzte-animationen.txt 2>&1 | tail -3
python3 $repo/docs/review/2026-12-23/werkzeuge/pr_pruefblatt.py main:finale /home/user/wt/b /home/user/pr-pruef/main-finale --ohne /tmp/ohne_finale.txt 2>&1 | tail -3
echo "MAIN FERTIG $(date +%H:%M:%S)"
