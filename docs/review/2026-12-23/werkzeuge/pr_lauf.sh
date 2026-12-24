#!/bin/bash
# pr_lauf.sh WORKTREE NR [NR …]: je PR neuesten Stand holen, auschecken, importieren, Prüfblätter bauen
wt=$1; shift
repo=/home/user/Max-against-the-world
for n in "$@"; do
  cd $repo
  git fetch -q origin "+refs/pull/$n/head:pr/$n" || echo "FETCH FEHLER $n"
  cd $wt && git checkout -q --detach pr/$n && git status --short | head -3
  echo "== PR $n $(git rev-parse --short=8 HEAD) $(date +%H:%M:%S)"
  timeout 1200 /root/.local/bin/godot --headless --path game --import >/dev/null 2>&1
  rm -rf /home/user/pr-pruef/$n
  python3 $repo/docs/review/2026-12-23/werkzeuge/pr_pruefblatt.py $n $wt /home/user/pr-pruef/$n 2>&1 | tail -3
done
echo "LAUF FERTIG $wt $(date +%H:%M:%S)"
