"""Modell 08/15 spült (PF-P07, Finale Wohnzimmer, FI_WOHN_NAR_0220 „Sie sieht einen Roboter beim Spülen“).

Thread „Offene Grafik und Animationen“, 5. Dezember 2026. Der Gemini-Posenbogen kam fünfmal leer zurück; die Pose
ist darum aus dem eigenen Blatt gebaut: Lesepose (lesen, Bild 2) ohne Zettel, dafür ein Teller in der hinteren Hand,
ein gelber Schwamm an der vorderen Faust, der auf und ab reibt, und Schaumblasen, die aufsteigen. Vier Bilder,
Schleife, als Ruhe im Wohnzimmer (finale.gd). Die Ofentür-Pose des Bogens gibt es schon (ofentuer_halten).

Aufruf: python3 tools/nacharbeit/roboter_spuelen.py (ersetzt eine vorhandene Animation spuelen).
"""
import json
from pathlib import Path

R = Path(__file__).resolve().parents[2]
import numpy as np
from PIL import Image
from scipy import ndimage
W=166;H=230
UM=(38,43,68,255); WEISS=(236,240,244,255); RAND=(175,192,201,255); SCH=(143,153,165,255)
GELB=(254,231,97,255); GELB2=(247,182,61,255)
def teller(f,cx,cy,rx,ry):
    for y in range(cy-ry-2,cy+ry+3):
        for x in range(cx-rx-2,cx+rx+3):
            if f[y,x,3]: continue
            d=np.hypot((x-cx)/rx,(y-cy)/ry)
            if d<=1.0+1.0/min(rx,ry):
                if d>1.0-0.6/min(rx,ry)*1.5: col=UM
                elif d>0.72: col=RAND
                elif x<cx-1 and d>0.45: col=SCH
                else: col=WEISS
                f[y,x]=col
def schwamm(f,x,y):
    for yy in range(y-1,y+6):
        for xx in range(x-1,x+7):
            rand = yy in (y-1,y+5) or xx in (x-1,x+6)
            f[yy,xx]= UM if rand else (GELB if yy<y+3 else GELB2)
def blase(f,x,y,r=1):
    for yy in range(y-r-1,y+r+2):
        for xx in range(x-r-1,x+r+2):
            d=np.hypot(xx-x,yy-y)
            if d<=r+0.5: f[yy,xx]=WEISS if (xx,yy)!=(x+r//2,y-r//2) else (255,255,255,255)
            elif d<=r+1.3 and f[yy,xx,3]==0: f[yy,xx]=RAND
def bauen(basis):
    f=basis.copy()
    pap=(np.all(f[...,:3]==(213,203,189),-1)|np.all(f[...,:3]==(191,186,179),-1))
    pap[:, :112]=False; pap[110:]=False
    f[pap]=0
    # Kontur des Zettels: dunkle Pixel, die nur noch an Leere grenzen
    for _ in range(2):
        a=f[...,3]>0
        nb=ndimage.convolve(a.astype(int),np.ones((3,3)),mode='constant')-a
        z=np.zeros_like(a); z[60:108,112:152]=True
        f[a&z&(nb<=2)]=0
    teller(f,136,82,7,18)
    out=[]
    blasen=[(141,62),(128,58),(146,70),(134,52)]
    faust=np.zeros(f.shape[:2],bool); faust[76:99,108:129]=f[76:99,108:129,3]>0
    faust&=~(np.all(f[...,:3]==RAND[:3],-1)|np.all(f[...,:3]==WEISS[:3],-1)|np.all(f[...,:3]==SCH[:3],-1))
    for i,dy in enumerate([-3,0,3,0]):
        g=f.copy()
        schwamm(g,125+(1 if dy==0 and i==1 else 0),84+dy)
        for j,(bx,by) in enumerate(blasen):
            yy=by-((i+j*2)%4)*3
            blase(g,bx+(1 if (i+j)%2 else 0),yy,1 if j%2 else 2)
        out.append(g)
    return out


def main():
    png = R / "game/grafik/figuren/hausmeister.png"
    jp = R / "game/daten/figuren/hausmeister.json"
    d = json.loads(jp.read_text(encoding="utf-8"))
    an = d["animationen"]
    assert d["bild"] == [W, H] and not d.get("spalten")
    im = np.asarray(Image.open(png).convert("RGBA"))
    n = im.shape[1] // W
    if "spuelen" in an:                      # erneut: alte Bilder (stehen am Ende) abschneiden
        n = an["spuelen"]["von"]
        del an["spuelen"]
    basis = im[:, (an["lesen"]["von"] + 1) * W:(an["lesen"]["von"] + 2) * W]
    neu = bauen(basis)
    Image.fromarray(np.concatenate([im[:, :n * W]] + neu, axis=1)).save(png)
    an["spuelen"] = {"von": n, "bilder": len(neu), "ms": 140, "schleife": True}
    jp.write_text(json.dumps(d, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print("roboter_spuelen: Bilder %d bis %d" % (n, n + len(neu) - 1))


if __name__ == "__main__":
    main()
