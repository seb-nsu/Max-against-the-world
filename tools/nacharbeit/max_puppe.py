"""Max-Baukasten (23.12.2026): Max-Gesten im Stehen in Seitenansicht aus dem Stand bauen.

Rumpf, Beine, Schuhe und Kopf bleiben Pixel aus Max' Stand (idle 0, Zelle 378x200). Neu gezeichnet werden nur Arm
(Schulter/Ellbogen/Hand über Winkel), Hände (Textraster HAND) und Mimik (gesicht()). Grund: die alten gezeichneten
Gestenposen haben andere Sohlen, einen dunklen Haarrand, blaue Hände und eine schmalere Figur als der Stand
(Sebastian 22.12.). Nicht geeignet für Gehen, Bücken, Sitzen, Hinknien, Springen.
Gemeinsame Datei der Max-Gestenpakete (P11–P13): eigene Hände/Posen ins eigene Gestenskript, nicht hierher.
Herkunft: /mnt/project-files/max-baukasten-probe-2026-12-23/skript/ (z.py + puppe.py).
"""
from math import cos, sin, radians, atan2, degrees  # noqa: F401
import json,subprocess,io
from PIL import Image,ImageDraw
R=str(__import__('pathlib').Path(__file__).resolve().parents[2])
def g(ref,p): return subprocess.run(['git','-C',R,'show',f'{ref}:{p}'],capture_output=True,check=True).stdout
def lade(b,f):
    ref=b if '/' in b or b=='HEAD' else 'origin/claude/project-thread-'+b
    if b=='main': ref='origin/main'
    j=json.loads(g(ref,f'game/daten/figuren/{f}.json')); im=Image.open(io.BytesIO(g(ref,f'game/grafik/figuren/{f}.png'))).convert('RGBA')
    return j,im
def zelle(j,im,i):
    w,h=j['bild']; n=im.width//w
    return im.crop((i%n*w,i//n*h,i%n*w+w,i//n*h+h))
def bilder(j,im,a):
    d=j['animationen'][a]; return [zelle(j,im,d['von']+k) for k in range(d['bilder'])]
def reihe(z,k=3,bg=(120,120,130,255),box=None):
    if box is None:
        bs=[x.getbbox() for x in z if x.getbbox()]; box=(min(b[0] for b in bs)-2,min(b[1] for b in bs)-2,max(b[2] for b in bs)+2,max(b[3] for b in bs)+2)
    w,h=box[2]-box[0],box[3]-box[1]
    o=Image.new('RGBA',(w*len(z),h),bg)
    for i,x in enumerate(z):
        c=x.crop(box); o.alpha_composite(c,(i*w,0))
    return o.resize((o.width*k,o.height*k),0)
def stapel(rs):
    o=Image.new('RGBA',(max(r.width for r in rs),sum(r.height+6 for r in rs)),(20,20,20,255)); y=0
    for r in rs: o.paste(r,(0,y)); y+=r.height+6
    return o

import numpy as np
from math import cos,sin,radians,atan2,degrees
from scipy import ndimage
F={'b':(58,68,102),'#':(24,20,37),'h':(115,62,57),'o':(38,43,68),'s':(232,183,150),'j':(18,78,137),'r':(228,59,68),'g':(90,105,136),'c':(44,232,245),'w':(255,255,255)}
def f(c): return np.array(F[c]+(255,),np.uint8)
j=json.load(open(f'{R}/game/daten/figuren/max.json',encoding='utf-8')); im=Image.open(f'{R}/game/grafik/figuren/max.png').convert('RGBA')
S=np.array(bilder(j,im,'idle')[0])   # idle 0 aus dem Arbeitsstand
H,W=S.shape[:2]
def kopfmaske():
    m=np.zeros((H,W),bool); a=S[...,3]>0
    m[:55]=a[:55]
    m[55,190:210]=a[55,190:210]; m[56:61,190:200]=a[56:61,190:200]
    for y in range(56,61):
        for x in range(190,200):
            if tuple(S[y,x,:3]) not in(F['s'],F['o']): m[y,x]=False
    m[55,:190]=False
    return m
KM=kopfmaske()
KOPF=np.where(KM[...,None],S,0).astype(np.uint8)
def basis():
    B=S.copy(); B[KM]=0
    hals=S.copy(); hals[:50]=0; hals[~KM]=0; B=np.where((hals[...,3]>0)[...,None],hals,B)   # Halsansatz bleibt stehen
    for y in range(72,80): B[y,180:198]=f('b')
    for y in range(80,124):
        for x in range(177,199 if y<96 else 200): B[y,x]=f('b')
    B[124,176:199]=f('b'); B[124,178:206]=f('#')
    for y in (125,126,127): B[y,177:200]=f('b')
    B[127,176]=f('o'); B[128,177:204]=f('o'); B[128,204:206]=f('o')
    for y in range(129,151):
        n=201 if y<144 else 200
        B[y,:n]=0; l=186 if y<142 else 187
        B[y,l]=f('o'); B[y,l+1:n]=f('j'); B[y,191]=f('#')
        if B[y,203,3]==0 and y<143: B[y,202]=f('j'); B[y,203]=f('o')
    B[129,186:204]=f('#'); B[125:128,205:206]=np.where(B[125:128,205:206]==f('#'),f('b'),B[125:128,205:206])
    # Tasche, wie in den gezeichneten Posen
    for x,y in((203,103),(202,104),(201,105),(200,106),(200,107),(199,108),(199,109),(198,110),(198,111),(197,112),(197,113),(196,114),(196,115),(196,116),(196,117),(196,118),(196,119)): B[y,x]=f('#')
    return B
BASIS=basis()
HAND={
'flach':((8,15),-90,"""
......oo.......
.....osso.oo...
.....ossoosso..
.....ossoosso..
......ossosso.o
.oo...ossossooso
osso..ossssssoso
ossoo.ossssssso.
.ossooossssssso.
.osssossssssso..
..ossssssssso...
..osssssssss o..
...osssssssso...
....osssssso....
....osssssso....
....osssssso...."""),
'stempel':((8,15),-90,"""
......oo.......
.....osso.oo...
.....ossoosso..
.....ossoosso..
......ossosso.o
.oo...ossossooso
osso..ossssssoso
ossoo.ossjjssso.
.ossoossjjjjsso.
.osssossjoojso..
..ossssssjjso...
..osssssssss o..
...osssssssso...
....osssssso....
....osssssso....
....osssssso...."""),
'locker':((4,0),90,"""
.osssso..
.ossssso.
.osssssso
.osssssoso
.ossssosso
.osssso.oo
.ososso
.ososso
..oosso
....oo."""),
'schale':((0,5),0,"""
...........oo...
..........osso..
........oosso...
.oooo..ossso....
osssssossssooooo
ossssssssssssssso
ossssssssssooooo
osssssssssssso..
.osssssssoooo...
..ooooooo......."""),
'ruecken':((4,0),90,"""
..ossssso....
.osssssssoo..
.ossssssssso.
osssssssoosso
ossossosso.oso
osososso...oo
osososso.....
.oososso.....
...ooosso....
......oo.....""")}
def hand(name,winkel):
    (ax,ay),grund,t=HAND[name]; z=t.strip('\n').split('\n'); w=max(map(len,z)); h=len(z)
    a=np.zeros((h,w),int); fl=' .'
    keys=list(F)
    for y,r in enumerate(z):
        for x,c in enumerate(r):
            if c not in ' .': a[y,x]=keys.index(c)+1
    dreh=winkel-grund; N=26; aus=np.zeros((2*N+1,2*N+1),int)
    if abs(dreh)<4: 
        for y in range(h):
            for x in range(w): aus[y-ay+N,x-ax+N]=a[y,x]
        return aus,keys,N
    c,s=cos(radians(dreh)),sin(radians(dreh)); q=5
    best=np.zeros(aus.shape,int)
    votes=np.zeros(aus.shape+(len(keys)+1,),int)
    for i in range(q):
        for k in range(q):
            yy,xx=np.mgrid[-N:N+1,-N:N+1].astype(float); yy+=(i+.5)/q-.5; xx+=(k+.5)/q-.5
            u=np.round(c*xx+s*yy+ax).astype(int); v=np.round(-s*xx+c*yy+ay).astype(int)
            ok=(u>=0)&(u<w)&(v>=0)&(v<h); val=np.zeros_like(u); val[ok]=a[v[ok],u[ok]]
            for y in range(2*N+1):
                votes[y,np.arange(2*N+1),val[y]]+=1
    aus=votes.argmax(-1); return aus,keys,N
def limb(pts,rad):
    q=3; yy,xx=np.mgrid[0:H*q,0:W*q]; yy=(yy+.5)/q-.5; xx=(xx+.5)/q-.5
    x0,x1=int(min(p[0] for p in pts)-14),int(max(p[0] for p in pts)+15); y0,y1=int(min(p[1] for p in pts)-14),int(max(p[1] for p in pts)+15)
    x0=max(x0,0);y0=max(y0,0)
    sl=(slice(y0*q,y1*q),slice(x0*q,x1*q)); X=xx[sl];Y=yy[sl]; m=np.zeros(X.shape,bool)
    for (a,b),(ra,rb) in zip(zip(pts,pts[1:]),zip(rad,rad[1:])):
        dx,dy=b[0]-a[0],b[1]-a[1]; L=dx*dx+dy*dy or 1
        t=np.clip(((X-a[0])*dx+(Y-a[1])*dy)/L,0,1); m|=np.hypot(X-a[0]-t*dx,Y-a[1]-t*dy)<=ra+(rb-ra)*t
    k=m.reshape((y1-y0),q,(x1-x0),q).sum((1,3))>q*q/2
    M=np.zeros((H,W),bool); g=k[:H-y0,:W-x0]; M[y0:y0+g.shape[0],x0:x0+g.shape[1]]=g; return M
def strich(c,a,b,maske,farbe):
    n=int(max(abs(a[0]-b[0]),abs(a[1]-b[1])))+1
    for i in range(n+1):
        x=round(a[0]+(b[0]-a[0])*i/n); y=round(a[1]+(b[1]-a[1])*i/n)
        if 0<=y<H and 0<=x<W and maske[y,x]: c[y,x]=f(farbe)
def arm(c,p,fern=False):
    """p: a1,l1,a2,l2 (Winkel 90 = nach unten, 0 = nach vorn), hand, hw (Handwinkel relativ), hz (Hand sichtbar 0..1)"""
    sx,sy=(196,76) if fern else (188,76)
    if 's' in p: sx,sy=p['s']
    e=(sx+p['l1']*cos(radians(p['a1'])),sy+p['l1']*sin(radians(p['a1'])))
    w=(e[0]+p['l2']*cos(radians(p['a2'])),e[1]+p['l2']*sin(radians(p['a2'])))
    u=(cos(radians(p['a2'])),sin(radians(p['a2']))); n=(-u[1],u[0])
    M=limb([(sx,sy),e,w],[9,8.6,6.4]); yy,xx=np.mgrid[0:H,0:W]; quer=(xx-w[0])*u[0]+(yy-w[1])*u[1]; M&=~((quer>1.6)&(np.hypot(xx-w[0],yy-w[1])<9))
    if p['hand'] and p['hz']>0.02:
        hv=p['a2']+p['hw']; a,keys,N=hand(p['hand'],hv)
        weg=(1-p['hz'])*13-1
        ox=round(w[0]-u[0]*weg); oy=round(w[1]-u[1]*weg)
        ys,xs=np.nonzero(a)
        for y,x in zip(ys,xs):
            Y,X=y-N+oy,x-N+ox
            if 0<=Y<H and 0<=X<W: c[Y,X]=f(keys[a[y,x]-1])
    if not fern: M&=~((yy<72)&(np.hypot(xx-sx,yy-sy)<12))
    koerper=c[...,3]>0
    inn=ndimage.binary_erosion(M); rand=M&~inn
    aussen=ndimage.binary_dilation(~(koerper|M))
    c[inn]=f('b')
    c[rand&aussen]=f('o'); c[rand&~aussen]=f('#')
    if not fern:                                          # Schulter offen lassen
        yy,xx=np.mgrid[0:H,0:W]; off=rand&~aussen&((xx-sx)*(e[0]-sx)+(yy-sy)*(e[1]-sy)<p['l1']*4)&(xx>180)&(xx<198)
        c[off]=f('b'); c[rand&(yy<=73)&(xx>179)&(xx<197)]=f('b')
    k=(w[0]-u[0]*2.5,w[1]-u[1]*2.5)                           # Bündchen
    strich(c,(k[0]+n[0]*7,k[1]+n[1]*7),(k[0]-n[0]*7,k[1]-n[1]*7),inn,'#')
    bieg=abs((p['a2']-p['a1']+180)%360-180)
    if bieg>35 and not fern:                               # Falten in der Armbeuge
        mitte=radians((p['a1']+180+p['a2'])/2 if abs(p['a1']+180-p['a2'])<180 else (p['a1']+180+p['a2'])/2+180); q=(cos(mitte),sin(mitte))
        strich(c,(e[0]+q[0]*9,e[1]+q[1]*9),(e[0]+q[0]*3,e[1]+q[1]*3),inn,'#')
        strich(c,(e[0]+q[0]*8-u[0]*4,e[1]+q[1]*8-u[1]*4),(e[0]+q[0]*4-u[0]*5,e[1]+q[1]*4-u[1]*5),inn,'o')
    return c
def gesicht(k,auge='',mund='',braue=0):
    k=k.copy()
    def p(x,y,c): k[y,x]=f(c)
    if auge=='zu':
        for x in range(203,208):
            for y in(39,40,41): p(x,y,'s')
        for x in range(203,208): p(x,41,'#')
    if auge=='unten':
        for x in range(203,208): p(x,39,'s'); p(x,40,'#')
        p(203,40,'s'); p(204,41,'w');p(205,41,'#');p(206,41,'#');p(207,41,'s')
    if auge=='gross':
        for x in range(203,208): p(x,38,'#')
        for y in(39,40,41):
            p(203,y,'s'); p(204,y,'w'); p(205,y,'w'); p(206,y,'#'); p(207,y,'#')
        p(203,39,'#'); p(206,37,'s'); p(207,37,'s'); p(206,36,'h'); p(207,36,'h')
    if auge=='halb':
        for x in range(203,208): p(x,39,'s'); p(x,40,'#')
    if braue:
        pass
    if mund=='press':
        for x in range(205,210): p(x,49,'#')
    if mund=='schief':
        for x in range(206,210): p(x,49,'s')
        for x,y in((206,50),(207,49),(208,49),(209,49),(205,51)): p(x,y,'#')
    if mund=='o':
        for x,y in((207,48),(208,48),(207,49),(208,49),(207,50),(208,50)): p(x,y,'#')
    return k
def bild(p):
    arme=p.get('nah'); c=np.zeros_like(S)
    if p.get('fern'): arm(c,p['fern'],True)
    if arme is None: B=S.copy(); B[KM&(np.arange(H)[:,None]<50)]=0
    else: B=BASIS
    m=B[...,3]>0; c[m]=B[m]
    k=gesicht(KOPF,p.get('auge',''),p.get('mund',''))
    t=p.get('neig',0); dy=round(p.get('kdy',0))
    n=np.zeros_like(k)
    for y in range(H):
        d=round(t*(58-y)/40)
        Y=y+dy
        if 0<=Y<H and k[y,:,3].any():
            r=np.roll(k[y],d,0); q=r[:,3]>0; 
            if y>=56: continue
            n[Y][q]=r[q]
    if 'adam' in p and p['adam']:
        y=p['adam']; c[y,199]=f('s');c[y+1,199]=f('s');c[y-1,199]=f('o');c[y,200]=f('o');c[y+1,200]=f('o');c[y+2,199]=f('o')
    q=n[...,3]>0; c[q]=n[q]
    if arme: arm(c,arme)
    return c
def misch(a,b,t):
    o={}
    for k in set(a)|set(b):
        x,y=a.get(k),b.get(k)
        if isinstance(x,dict) and isinstance(y,dict): o[k]=misch(x,y,t)
        elif isinstance(x,(int,float)) and isinstance(y,(int,float)) and not isinstance(x,bool) and k!='adam': o[k]=x+(y-x)*t
        else: o[k]=x if t<.5 else y
    return {k:v for k,v in o.items() if v is not None}
