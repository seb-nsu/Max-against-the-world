#!/usr/bin/env python3
"""Prüfer fi: ruft /home/user/werkzeug/fs auf und kürzt die Statusausgabe
(nur Schalter mit FI_, W3_FREUND, W1_GOBLIN; Werte ohne Welt 1 bis 4).
Aufruf: fi_fs.py LAUF "befehl" ...   (LAUF = Name unter /home/user/lauf)"""
import subprocess, sys, re
lauf = sys.argv[1]
ordner = lauf if lauf.startswith("/") else "/home/user/lauf/" + lauf
aus = subprocess.run(["/home/user/werkzeug/fs", ordner] + sys.argv[2:], capture_output=True, text=True)
for z in (aus.stdout + aus.stderr).splitlines():
    if z.startswith("Gesetzte Schalter:"):
        s = [x.strip() for x in z.split(":", 1)[1].split(",")]
        s = [x for x in s if re.match(r"(FI_|W3_FREUND|W1_GOBLIN|W1_WEG|BESUCHT_)", x)]
        print("Schalter (gefiltert):", ", ".join(s))
    elif z.startswith("Werte:"):
        w = re.findall(r"(\w+)=(\[[^\]]*\]|[^,]*)", z.split(":", 1)[1])
        w = [f"{k}={v}" for k, v in w if not re.match(r"W[1-4]_", k)]
        print("Werte (gefiltert):", ", ".join(w))
    else:
        print(z[:1500])
