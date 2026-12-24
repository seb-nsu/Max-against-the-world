#!/usr/bin/env python3
"""Tritt im Zombie-Tanz gegen den Takt (Zeitlupe), liest die Phase aus dem laufenden Spiel."""
import subprocess, sys, time, re
L = "/home/user/lauf/w4a-1"
def fs(*b):
    return subprocess.run(["/home/user/lauf/fsw", L, *b], capture_output=True, text=True).stdout
def lies(a):
    o = fs("lies " + a).strip().splitlines()[-1]
    return o
abstand = 60.0 / 118.0
letzter = -1
start = time.time()
modus = sys.argv[1] if len(sys.argv) > 1 else "gegen"
while time.time() - start < 150:
    o = lies("[S.minispiel._t, S.minispiel.tanz.punkte, S.minispiel._laeuft] if S.minispiel != null else []")
    m = re.findall(r"-?\d+\.?\d*|true|false", o)
    if len(m) < 3:
        print("ende:", o); break
    t = float(m[0]); p = m[1]; laeuft = m[2]
    if laeuft != "true":
        print("laeuft nicht mehr:", o); break
    nr = int(t // abstand) if t >= 0 else -1
    ph = (t / abstand) % 1.0
    ziel = (0.30 <= ph <= 0.55) if modus == "gegen" else (ph <= 0.08 or ph >= 0.9)
    if t >= 0 and nr != letzter and ziel:
        letzter = nr
        a = fs("drueck 100 150", "los 100 150")
        o2 = lies("[S.minispiel._t, S.minispiel.tanz.punkte] if S.minispiel != null else []")
        print("schlag %d phase %.2f punkte vorher %s -> %s" % (nr, ph, p, o2))
    time.sleep(0.03)
