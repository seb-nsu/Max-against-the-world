"""Tafeln: je Animation Stand-Sprite + alle Bilder in Abspielreihenfolge, vergrößert.
CQ_REPO=<Klon> tafel.py ZIELORDNER REF id|alle ... ; schreibt ID.png (bei Bedarf ID_2.png …) und tafeln.json"""
import sys,csv,json
from pathlib import Path
from anim import *
from PIL import ImageDraw,ImageFont
R=[r for r in csv.DictReader(open(Path(__file__).parent/'nacharbeit.csv',encoding='utf-8-sig'),delimiter=';') if r['blatt']]
F=ImageFont.load_default(size=15); BG=(120,135,150)
def fuss(im,W,H):
    o=Image.new('RGBA',(W,H)); o.paste(im,((W-im.width)//2,H-im.height)); return o
def laeufe(folge):
    L=[];
    for f in folge:
        if L and L[-1][0]==f: L[-1][1]+=1
        else: L.append([f,1])
    return L
def tafel(ref,fig,name,ziel,titel,breite=1800,hoch=1500,min_s=3,voll=False):
    A=anim(ref,fig,name); st=anim(ref,fig,'idle')
    L=laeufe(A['folge'])
    # Schleifen im Pendel: jede Zelle nur einmal zeigen, Reihenfolge steht im Kopf
    gesehen=set(); K=[]
    t=0
    for i,n in L:
        neu=i not in gesehen; gesehen.add(i)
        if neu or voll: K.append((f'Zelle {i}  ab {t} ms, {n*A["ms"]} ms',A['zellen'][i]))
        t+=n*A['ms']
    if name!='idle' and st: K=[('STAND',st['zellen'][st['folge'][0]])]+K
    W=max(z.width for _,z in K); H=max(z.height for _,z in K); W+=W%2
    K=[(l,fuss(z,W,H)) for l,z in K]
    bb=[z.getchannel('A').getbbox() for _,z in K if z.getchannel('A').getbbox()]
    x0=max(0,min(b[0] for b in bb)-2);y0=max(0,min(b[1] for b in bb)-2);x1=min(W,max(b[2] for b in bb)+2);y1=min(H,max(b[3] for b in bb)+2)
    w,h=x1-x0,y1-y0; s=min_s
    if len(K)/(max(1,breite//(w*s+6))*max(1,(hoch-24)//(h*s+22)))>6: s=2
    n=max(1,breite//(w*s+6)); 
    if len(K)<=n:  # größer, wenn Platz
        while s<6 and len(K)*(w*(s+1)+6)<=breite and h*(s+1)<900: s+=1
        n=max(1,breite//(w*s+6))
    zl=max(1,(hoch-24)//(h*s+22)); je=n*zl; S=[K[i:i+je] for i in range(0,len(K),je)]; out=[]
    for p,seite in enumerate(S):
        nn=min(n,len(seite)); zz=-(-len(seite)//n)
        im=Image.new('RGB',(max(nn*(w*s+6),900),24+zz*(h*s+22)),(40,40,48)); d=ImageDraw.Draw(im)
        d.text((4,3),f'{titel}  {"Schleife" if A["schleife"] else "einmal"} {A["ms"]} ms/Bild, gesamt {len(A["folge"])*A["ms"]} ms  Folge {",".join(map(str,A["folge"]))}'[:230],fill=(255,230,120),font=F)
        for i,(l,z) in enumerate(seite):
            x,y=i%n*(w*s+6),24+i//n*(h*s+22)
            q=Image.new('RGBA',(w,h),BG+(255,)); q.alpha_composite(z.crop((x0,y0,x1,y1)))
            im.paste(q.resize((w*s,h*s),0).convert('RGB'),(x,y+20)); d.text((x+2,y+2),l,fill='white',font=F)
        f=ziel/(titel.split(' ')[0].replace('/','__')+(f'_{p+1}' if len(S)>1 else '')+'.png'); im.save(f); out.append(f.name)
    return out,A,s
def eins(j):
    ziel,ref=Path(sys.argv[1]),sys.argv[2]
    o,A,s=tafel(ref,j[0],j[1],ziel,f'{j[0]}/{j[1]}'); return f'{j[0]}/{j[1]}',o,s
if __name__=='__main__':
    ziel=Path(sys.argv[1]); ziel.mkdir(parents=True,exist_ok=True); ref=sys.argv[2]; w=sys.argv[3:]
    J=sorted({(r['blatt'],r['animation']) for r in R if w==['alle'] or f"{r['blatt']}/{r['animation']}" in w or r['blatt'] in w})
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(4) as p: res=list(p.map(eins,J,chunksize=4))
    json.dump({k:{'dateien':o,'skala':s} for k,o,s in res},open(ziel/'tafeln.json','w'),indent=0)
    print(len(res),sum(len(o) for _,o,_ in res))
