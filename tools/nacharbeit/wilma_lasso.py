"""Wonder Wilma: Lasso statt Springseil (Sebastian 05.12.: „das seil sieht so aus als ob sie seil springen will“).

Thread „Offene Grafik und Animationen“, 5. Dezember 2026. Auf dem Stand hing das Seil als große Schlaufe über ihrem
Kopf, von Hand zu Hand, wie ein Springseil. Neu:
- Stand, Reden, Ausgangsbilder der Gesten: Seil entfernt, aufgerollt (drei Ringe) in der unteren Hand.
- zeigen: das lang herabhängende Seil wird zur Rolle; joggen: Springseil-Schlaufe weg, Rolle in der rechten Hand.
- seil_schwingen: vier neue Bilder aus der Wurfpose P1 (Bild 11): flache Schlaufe über dem Kopf, Knoten und Speiche
  laufen einmal herum, vordere Hälfte vor dem Haar. Folge: Stand, dann drei Umdrehungen, Stand.
- seil_werfen bleibt (Schlaufe über dem Kopf, dann Wurf).

Achtung: tools/grafik_w4/gesten_w4.py für wonder_wilma überschreibt das; danach dieses Skript erneut laufen lassen.
Aufruf: python3 tools/nacharbeit/wilma_lasso.py (läuft nur einmal, erkennt den fertigen Stand an seil_schwingen).
"""
import json
from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image
from scipy import ndimage

R = Path(__file__).resolve().parents[2]
W=196; H=223
UM=(38,43,68,255); CR=(251,236,171,255); PK=(243,128,185,255)
SEIL={UM[:3],CR[:3],PK[:3]}

def seil_weg(f):
    a=f[...,3]>0
    body=ndimage.binary_dilation(ndimage.binary_opening(a,np.ones((5,5))),np.ones((3,3)))&a
    thin=a&~body
    lab,n=ndimage.label(thin,np.ones((3,3)))
    s=ndimage.sum(thin,lab,range(1,n+1))
    weg=np.isin(lab,[i+1 for i,v in enumerate(s) if v>40])
    out=f.copy(); out[weg]=0
    # Reste: Creme/Seilrosa nahe am entfernten Seil
    nah=ndimage.binary_dilation(weg,np.ones((9,9)))
    rgb=out[...,:3]
    rest=nah&(out[...,3]>0)&(np.all(rgb==CR[:3],-1)|np.all(rgb==PK[:3],-1))
    out[rest]=0
    # einzelne Pixel ohne Nachbarn (Konturstummel) nahe am Seil
    for _ in range(2):
        a=out[...,3]>0
        nb=ndimage.convolve(a.astype(int),np.ones((3,3)),mode='constant')-a
        lose=a&nah&(nb<=1)
        out[lose]=0
    return out

def ring(f,cx,cy,rx,ry,phase=0.0,vorn=None,nur_frei=True):
    """Seilring; vorn(y,x,ang)->True: auch über Figur malen."""
    h,w=f.shape[:2]
    for y in range(int(cy-ry-3),int(cy+ry+4)):
        for x in range(int(cx-rx-3),int(cx+rx+4)):
            if not(0<=x<w and 0<=y<h): continue
            dx=(x-cx)/rx; dy=(y-cy)/ry; d=np.hypot(dx,dy)
            g=abs(d-1)*min(rx,ry)
            if g>=1.6: continue
            ang=np.arctan2(dy,dx)
            frei = f[y,x,3]==0 or tuple(f[y,x,:3]) in SEIL
            if nur_frei and not frei and not (vorn and vorn(y,x,ang)): continue
            if g<0.6:
                col=PK if int((ang+np.pi+phase)/(2*np.pi)*30)%5==0 else CR
            else: col=UM
            f[y,x]=col

def linie(f,p,q,dick=True):
    n=int(max(abs(q[0]-p[0]),abs(q[1]-p[1])))+1
    pts=[(round(p[0]+(q[0]-p[0])*t/n),round(p[1]+(q[1]-p[1])*t/n)) for t in range(n+1)]
    for x,y in pts:
        for ox in (-1,0,1):
            for oy in (-1,0,1):
                xx,yy=x+ox,y+oy
                if 0<=xx<f.shape[1] and 0<=yy<f.shape[0] and (f[yy,xx,3]==0):
                    f[yy,xx]=UM
    for x,y in pts:
        if 0<=x<f.shape[1] and 0<=y<f.shape[0] and (f[y,x,3]==0 or tuple(f[y,x,:3]) in SEIL):
            f[y,x]=CR

def coil(f,hx,hy):
    for (dx,dy,rx,ry) in [(5,18,7,13),(8,20,6,12),(3,19,6,13)]:
        ring(f,hx+dx,hy+dy,rx,ry)

def hand_unten_links(f,y0=90,y1=106):
    ys,xs=np.nonzero(f[y0:y1,:,3]>0); i=np.argmin(xs); return int(xs[i]),int(ys[i])+y0

def reste_fuellen(f, zone, runden=4):
    """Seilfarben in der Zone (Creme, Seilrosa und angrenzende Seilkontur) durch die Mehrheitsfarbe der Nachbarn ersetzen."""
    out=f.copy()
    for _ in range(runden):
        rgb=out[...,:3]; a=out[...,3]>0
        cs=(np.all(rgb==CR[:3],-1)|np.all(rgb==PK[:3],-1))&a
        um=np.all(rgb==UM[:3],-1)&a&ndimage.binary_dilation(cs,np.ones((3,3)))
        R=(cs|um)&zone
        if not R.any(): break
        ys,xs=np.nonzero(R); neu=out.copy()
        for y,x in zip(ys,xs):
            y0,y1,x0,x1=max(0,y-2),y+3,max(0,x-2),x+3
            blk=out[y0:y1,x0:x1].reshape(-1,4); m=(~R[y0:y1,x0:x1]).reshape(-1)
            c=[tuple(v) if v[3]>0 else (0,0,0,0) for v in blk[m]]
            if not c: continue
            neu[y,x]=Counter(c).most_common(1)[0][0]
        out=neu
    return out

def entseilen(f, bbox_rand=6):
    o=seil_weg(f)
    weg=(f[...,3]>0)&(o[...,3]==0)
    zone=ndimage.binary_dilation(weg,np.ones((2*bbox_rand+1,)*2))
    return reste_fuellen(o,zone)

def rechteck(x0,x1,y0,y1):
    z=np.zeros((H,W),bool); z[y0:y1,x0:x1]=True; return z
ZONEN={14:[(95,107,128,200),(40,92,198,223)],16:[(98,120,108,138),(130,152,126,140)],
       11:[(74,112,22,42),(150,162,14,26)],9:[(74,112,22,42),(150,162,14,26)]}
def entseilen2(f,k):
    o=entseilen(f)
    for z in ZONEN.get(k,[]):
        zz=rechteck(*z)
        o=reste_fuellen(o,zz)
        # lose Pixel in der Zone
        a=o[...,3]>0
        nb=ndimage.convolve(a.astype(int),np.ones((3,3)),mode='constant')-a
        o[a&zz&(nb<=1)]=0
    return o

def kruemel_weg(o,maxpx=80):
    a=o[...,3]>0
    lab,n=ndimage.label(a,np.ones((3,3)))
    s=ndimage.sum(a,lab,range(1,n+1))
    o[np.isin(lab,[i+1 for i,v in enumerate(s) if v<maxpx])]=0
    return o

LEEREN={14:[(0,82,200,223)]}
def sauber(f,k):
    o=kruemel_weg(entseilen2(f,k))
    for x0,x1,y0,y1 in LEEREN.get(k,[]): o[y0:y1,x0:x1]=0
    return o

def coil_rechts(f,hx,hy):
    for (dx,dy,rx,ry) in [(-3,17,7,13),(-6,19,6,12),(-1,18,6,13)]:
        ring(f,hx+dx,hy+dy,rx,ry)

def knoten(f,x,y):
    for oy in (-2,-1,0,1,2):
        for ox in (-2,-1,0,1,2):
            xx,yy=x+ox,y+oy
            if not(0<=xx<W and 0<=yy<H): continue
            if max(abs(ox),abs(oy))==2: 
                if f[yy,xx,3]==0: f[yy,xx]=UM
            else: f[yy,xx]=PK if (ox,oy)==(0,0) else CR

def schwung(basis,t,hand=(143,51)):
    f=basis.copy()
    cx=108+4*np.cos(t); cy=18+1.5*np.sin(t); rx=56+3*np.sin(t); ry=15
    ring(f,cx,cy,rx,ry,phase=-t,vorn=lambda y,x,a: a>0.15 and a<np.pi-0.15)
    kx=int(round(cx+rx*np.cos(t))); ky=int(round(cy+ry*np.sin(t)))
    linie(f,hand,(kx,ky))
    knoten(f,kx,ky)
    return f


def main():
    png = R / "game/grafik/figuren/wonder_wilma.png"
    jp = R / "game/daten/figuren/wonder_wilma.json"
    d = json.loads(jp.read_text(encoding="utf-8"))
    an = d["animationen"]
    if an["seil_schwingen"]["bilder"] == 5:
        raise SystemExit("wilma_lasso: schon umgebaut (seil_schwingen hat fünf Bilder)")
    assert d["bild"] == [W, H] and an["seil_schwingen"]["von"] == 8 and an["joggen"]["von"] == 15
    im = np.asarray(Image.open(png).convert("RGBA"))
    fr = lambda k: im[:, k * W:(k + 1) * W].copy()
    neu = {}
    for k in list(range(0, 9)) + [10, 13, 15]:          # Stand-artige Bilder: Rolle in der unteren Hand
        f = sauber(fr(k), k)
        coil(f, *hand_unten_links(f))
        neu[k] = f
    f = sauber(fr(14), 14)
    coil(f, *hand_unten_links(f, 128, 146))
    neu[14] = f
    f = sauber(fr(16), 16)
    ys, xs = np.nonzero(f[124:140, :, 3] > 0)
    i = int(np.argmax(xs))
    coil_rechts(f, int(xs[i]) - 3, int(ys[i]) + 124)
    neu[16] = f
    basis = sauber(fr(11), 11)
    coil(basis, *hand_unten_links(basis, 126, 142))
    spin = [schwung(basis, t) for t in np.linspace(0, 2 * np.pi, 5)[:4]]
    bilder = [neu.get(k, fr(k)) for k in range(9)] + spin + [neu.get(k, fr(k)) for k in range(10, 17)]
    Image.fromarray(np.concatenate(bilder, axis=1)).save(png)
    for name, a in an.items():
        if a["von"] > 8:
            a["von"] += 3
    an["seil_schwingen"].update(bilder=5, ms=90, folge=[0, 0] + [1, 2, 3, 4] * 3 + [0, 0])
    d["quelle"] = d.get("quelle", "") + "; Lasso: tools/nacharbeit/wilma_lasso.py"
    jp.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("wilma_lasso: Blatt %d Bilder, seil_schwingen 5 Bilder" % len(bilder))


if __name__ == "__main__":
    main()
