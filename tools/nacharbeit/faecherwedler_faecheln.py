"""Fächerwedler fächelt ruhig (AP-07 Punkt 4, R5-AN-61, 4. Dezember 2026).

Bisher drei Posen zu 120 ms: Der Fächer sprang je Bild ein Drittel des Wegs von Kopfhöhe zum Boden. Jetzt 8 Bilder
aus der waagerechten Pose (Bild 17 im Blatt): Beine und Schurz stehen, Arme, Stange und Fächer schwingen
um die Schulter um ±14 Grad (Kosinus, weich an den Umkehrpunkten); der Oberkörper schwingt um die Hüfte
um ±2,5 Grad ein Bild später mit (Sebastian, 4.12.). Die Stange vor der Brust wird mitgenommen,
die Brust dahinter aus der Haut darüber aufgefüllt.

Aufruf: python3 tools/nacharbeit/faecherwedler_faecheln.py (baut faecheln im Blatt neu, idempotent über Bild 17
nur beim ersten Lauf: danach liegt die Quelle als tools/nacharbeit/quellen/faecherwedler_waagerecht.png bei)
"""
import json, math, sys, tempfile
from pathlib import Path
import numpy as np
from PIL import Image

R = str(Path(__file__).resolve().parents[2]) + "/"
sys.path.insert(0, R + "tools/grafik_w3")
import figuren_einbau as fe  # noqa: E402
QUELLE = Path(R + "tools/nacharbeit/quellen/faecherwedler_waagerecht.png")
d = json.load(open(R + "game/daten/figuren/faecherwedler.json")); W, H = d["bild"]
if not QUELLE.exists():
    im = Image.open(R + "game/grafik/figuren/faecherwedler.png").convert("RGBA"); sp = im.width // W
    QUELLE.parent.mkdir(exist_ok=True)
    i = d["animationen"]["faecheln"]["von"] + 1
    im.crop(((i % sp) * W, (i // sp) * H, (i % sp) * W + W, (i // sp) * H + H)).save(QUELLE)
f = Image.open(QUELLE).convert("RGBA")
a=np.asarray(f).copy()
ys,xs=np.mgrid[0:H,0:W]
op=a[...,3]>0
# Arme und Fächer rechts der Brust; links nur die Stange selbst (vorher nahm der Ausschnitt Haut vom Rücken mit)
arm=op&(((xs>=190)&(ys<=118))|((xs>=172)&(ys>=86)&(ys<=118)))
stange=op&(xs>=125)&(xs<172)&(np.abs(ys-(115-0.27*(xs-131)))<=2.2)
arm=arm|stange
base=a.copy();base[arm]=0
# Löcher in Brust und Bauch hinter der Stange: von oben auffüllen
for y,x in zip(*np.nonzero(stange)):
    if x<=150:
        for dy in (1,2,3,-1,-2,-3):
            q=a[y-dy,x]
            if q[3]>0 and not stange[y-dy,x]:
                base[y,x]=q;break
    else:
        for dy in (3,4,5,6,-3,-4,-5,-6):
            q=a[y-dy,x]
            if q[3]>0 and not stange[y-dy,x] and int(q[0])>120:
                base[y,x]=q;break
lay=np.zeros_like(a);lay[arm]=a[arm]
L=Image.fromarray(lay)
P=(172,95)
HUEFTE=(160,124)
bilder=[]
N=8
for i in range(N):
    w=14*math.cos(2*math.pi*i/N)   # Grad, positiv = Fächer hoch
    r=L.rotate(w,resample=Image.NEAREST,center=P)
    b=Image.fromarray(base);b.alpha_composite(r)
    z=np.asarray(b).copy();al=z[...,3]>0
    # Lücken an der Naht (Schulter) schließen: leer, aber links und rechts oder oben und unten voll
    for y in range(80,125):
        for x in range(150,200):
            if not al[y,x] and ((al[y,x-1] and al[y,x+1]) or (al[y-1,x] and al[y+1,x])):
                z[y,x]=z[y,x-1] if al[y,x-1] else z[y-1,x]
    # Oberkörper schwingt mit (Sebastian 4.12.): um die Hüfte, ein Bild verzögert, höchstens 2,5 Grad
    k = 2.5 * math.cos(2 * math.pi * (i - 1) / N)
    oben = z.copy(); oben[HUEFTE[1]:] = 0
    unten = z.copy(); unten[:HUEFTE[1]] = 0
    g = Image.fromarray(unten); g.alpha_composite(Image.fromarray(oben).rotate(k, resample=Image.NEAREST, center=HUEFTE))
    bilder.append(g)

tmp = Path(tempfile.mkdtemp()); png = tmp / "faecherwedler_faecheln.png"
streifen = Image.new("RGBA", (W * N, H))
for i, b in enumerate(bilder):
    streifen.paste(b, (i * W, 0))
streifen.save(png)
js = png.with_suffix(".json")
js.write_text(json.dumps({"bilder": N, "ms": 110, "schleife": True, "bild": [W, H]}), encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("faecherwedler")
fe.zusammensetzen("faecherwedler", Wb, Hb, anims, [("faecheln", js)], bericht)
print("\n".join(bericht))
