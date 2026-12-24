"""Gleichmäßiges Gang-Skelett (COCO-18) für PixelLab animate_with_skeleton_v3, Paket P5 Nachbesserung 23.12.2026.

Sebastian 22.12.: Goblin/Alwin Schrittfolge unklar, Grimmzahn rutscht und zieht den linken Fuß nach. Ursache: Die
Meshy-Winkel ließen den Standfuß 3–4 Bilder stehen und dann springen, der zweite Fuß setzte kaum auf. Hier stattdessen:
Standfuß 60 % des Zyklus gleichmäßig nach hinten (S px), Spielbein im Bogen vor (Hub 25 % der Beinlänge), das andere
Bein um einen halben Zyklus versetzt, Knie per Zwei-Glieder-IK nach vorn, Hüfte so hoch wie der Standfuß erlaubt.
Arme, Kopf und Rumpf bleiben wie im Stand (nur mit der Hüfte auf und ab).

Stand-Skelette (estimate_skeleton, von Hand nachgesetzt): quellen/stufe_c/pl5_stand_skelette.json.
Aufruf: python3 tools/nacharbeit/gang_skelett.py <fid> <S> [bilder] [streck] > skelett.json
Verwendet: grimmzahn 32, goblin_2 30 (Hub 0,35), alwin 50, humbert 56 (streck 0,995, sonst sackt der Körper 10 px ab).
"""
import json
import math
import sys
from pathlib import Path

E = json.loads((Path(__file__).resolve().parent / "quellen/stufe_c/pl5_stand_skelette.json").read_text())
GR = {"kommissar": (104, 198), "humbert": (218, 207), "rotkaeppchen": (102, 168), "toadi": (80, 110),
      "zeldina_finale": (138, 201), "alwin": (198, 215), "faehrmann": (150, 202), "goblin_2": (88, 138),
      "gollo": (194, 148), "grimmzahn": (138, 160)}


def z(l):
    return 1 if l.startswith("RIGHT") or l == "NOSE" else (-1 if l.startswith("LEFT") else 0)
def ik(hx,hy,ax,ay,Lo,Lu):
    dx,dy=ax-hx,ay-hy; d=math.hypot(dx,dy); d=min(d,(Lo+Lu)*0.999)
    a=math.atan2(dy,dx); c=(Lo*Lo+d*d-Lu*Lu)/(2*Lo*d); c=max(-1,min(1,c)); b=math.acos(c)
    # Knie nach vorn (+x): Winkel so wählen, dass kx > Linie
    k1=(hx+Lo*math.cos(a-b),hy+Lo*math.sin(a-b)); k2=(hx+Lo*math.cos(a+b),hy+Lo*math.sin(a+b))
    return k1 if k1[0]>k2[0] else k2
def bau(fid,n=12,S=30,hub=0.25,stand=0.6,bob=0.5,vor=0.0,streck=0.97):
    W,H=GR[fid]; P={p['label']:(p['x']*W,p['y']*H) for p in E[fid]}
    L=lambda a,b: math.hypot(P[a][0]-P[b][0],P[a][1]-P[b][1])
    Lo=(L('RIGHT HIP','RIGHT KNEE')+L('LEFT HIP','LEFT KNEE'))/2; Lu=(L('RIGHT KNEE','RIGHT LEG')+L('LEFT KNEE','LEFT LEG'))/2
    boden=max(P['RIGHT LEG'][1],P['LEFT LEG'][1]); hx=(P['RIGHT HIP'][0]+P['LEFT HIP'][0])/2; hy0=(P['RIGHT HIP'][1]+P['LEFT HIP'][1])/2
    sc=H/207; Lg=(Lo+Lu)*streck
    def fuss(p):
        p%=1
        if p<stand: return S/2-S*p/stand, 0.0, True
        u=(p-stand)/(1-stand); return -S/2+S*(0.5-0.5*math.cos(math.pi*u)), hub*(Lo+Lu)*math.sin(math.pi*u), False
    hys=[]
    for i in range(n):
        p=i/n; need=[]
        for ph in (p,p+0.5):
            fx,fy,st=fuss(ph)
            if st: need.append(boden-math.sqrt(max(Lg*Lg-(fx-vor)**2,1)))
        hys.append(max(need))  # Hüfte so hoch wie der Standfuß erlaubt
    hmin=min(hys); hmax=max(hys)
    first=[{"label":l,"x":round(x/W,4),"y":round(y/H,4),"z_index":z(l)} for l,(x,y) in P.items()]
    frames=[]
    for i in range(n):
        p=i/n; hyy=hmax-(hmax-hys[i])*bob; dy=hyy-hy0; kp=[]
        for l,(x,y) in P.items():
            if 'HIP' in l or 'KNEE' in l or l.endswith(' LEG'): continue
            kp.append({"label":l,"x":round(x/W,4),"y":round((y+dy)/H,4),"z_index":z(l)})
        for lab,ph,dx in (('RIGHT',p,2*sc),('LEFT',p+0.5,-6*sc)):
            fx,fy,st=fuss(ph); x0=hx+dx; ax=hx+vor+fx+dx*0.5; ay=boden-fy
            kx,ky=ik(x0,hyy,ax,ay,Lo,Lu)
            kp+=[{"label":f"{lab} HIP","x":round(x0/W,4),"y":round(hyy/H,4),"z_index":z(lab)},
                 {"label":f"{lab} KNEE","x":round(kx/W,4),"y":round(ky/H,4),"z_index":z(lab)},
                 {"label":f"{lab} LEG","x":round(ax/W,4),"y":round(ay/H,4),"z_index":z(lab)}]
        frames.append(kp)
    return first,frames,dict(Lo=round(Lo,1),Lu=round(Lu,1),hx=round(hx,1),boden=round(boden,1),bob=round((hmax-hmin)*bob,1))
if __name__=='__main__':
    fid=sys.argv[1]; S=float(sys.argv[2]); n=int(sys.argv[3]) if len(sys.argv)>3 else 12
    streck=float(sys.argv[4]) if len(sys.argv)>4 else 0.97
    f,fr,info=bau(fid,n=n,S=S,streck=streck)
    json.dump({"first": f, "frames": fr, "info": info}, sys.stdout, separators=(",", ":"))
