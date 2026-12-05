"""Gang der XXL-Ziege mit weich gebogenen Beinen (AP-06, 4. Dezember 2026).

Verlauf: gedrehte Beine (vierbeiner_gang.py) wirkten „addiert und nicht organisch“, von Meshy nachgemalte Beine
passten im Stil nicht zum gezeichneten Fell (drei von vier Bildern kamen fotorealistisch) und wirkten am Fellrand
„abgeschnitten“. Jetzt bleiben die gezeichneten Beine aus dem Stand erhalten und werden gebogen statt gedreht:
oben unter den Fellfransen verschiebt sich nichts, nach unten wächst der Ausschlag weich an (erst quadratisch, dann
gerade), beim Vorschwingen knickt der Unterschenkel ab dem Knie nach hinten und das Bein wird etwas gestaucht
(Huf hebt sich). Standphase 60 Prozent, Katzengang, 16 Bilder zu 75 ms (Sebastian: „etwas runder noch“), Standphase halb linear, halb weich, der Körper wippt um 1 px. Sebastian: „das sieht
schon besser aus“.

Aufruf: python3 tools/nacharbeit/xxl_ziege_beine.py [--probe ziel.png], danach python3 tools/schritt.py
"""
import json, math, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R / "tools" / "grafik_w3"))
import figuren_einbau as fe  # noqa: E402

d = json.loads((R / "game/daten/figuren/xxl_ziege.json").read_text(encoding="utf-8"))
W, H = d["bild"]
stand = np.asarray(Image.open(R / "game/grafik/figuren/xxl_ziege.png").convert("RGBA").crop((0, 0, W, H)))

STAND=0.6
def biege(a, beine, winkel, hub, bilder=16, beuge=30, wippen=1, weich=10):
    H0=a.shape[0]; a=np.pad(a,((0,4),(0,0),(0,0))); h,w=a.shape[:2]
    koerper=a.copy(); teile=[]
    for x0,x1,phase,oben,knie in beine:
        m=np.zeros((h,w),bool); m[oben:,x0:x1]=a[oben:,x0:x1,3]>0
        lab,n=ndimage.label(m); g=np.bincount(lab.ravel()); g[0]=0
        bein=lab==g.argmax()
        t=np.zeros_like(a); t[bein]=a[bein]; koerper[bein]=0
        rest=m&~bein; rest[:oben+12]=False; koerper[rest]=0
        ys,xs=np.nonzero(bein)
        teile.append((t,phase,ys.min(),ys.max(),knie))
    A=math.radians(winkel); out=[]
    Y,X=np.mgrid[0:h,0:w]
    for i in range(bilder):
        o=np.zeros_like(a)
        for t,phase,top,fuss,knie in teile:
            p=(i/bilder+phase)%1
            if p<STAND: wk,hb,kb=A*(0.5*(1-2*p/STAND)+0.5*math.cos(math.pi*p/STAND)),0.,0.   # halb linear, halb weich: rund ohne Rutschen
            else:
                q=(p-STAND)/(1-STAND)
                wk=-A+2*A*(0.5-0.5*math.cos(math.pi*q)); hb=hub*math.sin(math.pi*q); kb=math.radians(beuge)*math.sin(math.pi*q)
            s=np.clip(Y-top,0,None).astype(float)
            L=np.where(s<weich,s*s/(2*weich),s-weich/2)
            dx=L*math.tan(wk)
            dk=np.clip(Y-knie,0,None).astype(float)
            dx-=dk*math.tan(kb)
            lang=fuss-top
            sy=np.where(Y>top, top+(Y-top)*lang/max(lang-hb,1), Y)
            sx=np.rint(X-dx).astype(int); sy=np.rint(sy).astype(int)
            ok=(sx>=0)&(sx<w)&(sy>=0)&(sy<h)
            src=np.zeros_like(a); src[ok]=t[sy[ok],sx[ok]]
            v=src[...,3]>0; o[v]=src[v]
        dy=int(round(wippen*(0.5-0.5*math.cos(4*math.pi*i/bilder))))
        k=np.zeros_like(a); k[dy:]=koerper[:h-dy]
        v=k[...,3]>0; o[v]=k[v]
        lab,n=ndimage.label(o[...,3]>0,structure=np.ones((3,3)))
        g=np.bincount(lab.ravel()); g[0]=0
        o[(lab>0)&(g[lab]<30)]=0
        out.append(o[:H0])
    return out

# Spalten der Beine (ferne zuerst): x0, x1, Phase, erste Zeile, Knie
bilder = biege(stand, [(72, 110, .5, 196, 222), (204, 242, .75, 196, 222), (24, 62, 0, 196, 222),
                       (166, 204, .25, 196, 222)], winkel=16, hub=6, beuge=30, wippen=1)
tmp = Path(tempfile.mkdtemp())
png = tmp / "xxl_ziege_gehen.png"
s = Image.new("RGBA", (W * len(bilder), H))
for k, b in enumerate(bilder):
    s.paste(Image.fromarray(b), (k * W, 0))
if "--probe" in sys.argv:
    s.save(sys.argv[-1])
    sys.exit()
s.save(png)
png.with_suffix(".json").write_text(json.dumps({"bilder": len(bilder), "ms": 75, "schleife": True, "bild": [W, H]}),
                                    encoding="utf-8")
bericht = []
Wb, Hb, anims = fe.bestehendes_blatt("xxl_ziege")
fe.zusammensetzen("xxl_ziege", Wb, Hb, anims, [("gehen", png.with_suffix(".json"))], bericht, fest={"gehen"})
print("\n".join(bericht))
