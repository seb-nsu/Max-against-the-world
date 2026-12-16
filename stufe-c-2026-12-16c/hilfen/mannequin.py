import sys, math
from PIL import Image, ImageDraw
out=sys.argv[1]
S=4  # scale
TH,SH,UA,FA=48,48,36,34
# (bounce, N_thigh,N_shin, F_thigh,F_shin, N_sh,N_fa, F_sh,F_fa)
A=[(0,  30,15,  -30,-55,  -45,40,  40,130),
   (8,  8,-12,  -5,-115, -20,70,  15,110),
   (2, -35,-45,  82,8,     40,130, -45,40),
   (-8,-25,-105, 45,22,    40,125, -40,45)]
def swap(p):
    b,nt,ns,ft,fs,nsh,nfa,fsh,ffa=p
    return (b,ft,fs,nt,ns,fsh,ffa,nsh,nfa)
B=[swap(p) for p in A]
def v(a,l): r=math.radians(a); return (math.sin(r)*l, math.cos(r)*l)
LIGHT=(40,150,220); DARK=(20,50,110); SKIN=(170,110,70); OUT=(20,20,40); SAND=(110,60,30); WHITE=(255,255,255)
def figur(d,ox,gy,p,lab):
    b,nt,ns,ft,fs,nsh,nfa,fsh,ffa=p
    # hip height so that the lowest foot of standing poses is on gy
    def foot(t,sh): k=v(t,TH); f=v(sh,SH); return (k[0]+f[0],k[1]+f[1])
    low=max(foot(nt,ns)[1],foot(ft,fs)[1])
    hy=gy-low if b>=0 else gy-low-12
    if b>0: hy=gy-low  # down: whatever leg on ground
    hip=(ox,hy)
    lean=16
    t=v(180-lean,70); sh=(hip[0]+t[0],hip[1]+t[1])
    def P(a): return (a[0]*S,a[1]*S)
    def limb(base,a1,l1,a2,l2,col,stripe,isleg):
        k=(base[0]+v(a1,l1)[0],base[1]+v(a1,l1)[1]); e=(k[0]+v(a2,l2)[0],k[1]+v(a2,l2)[1])
        w=16 if isleg else 13
        for a_,b_ in ((base,k),(k,e)):
            d.line([P(a_),P(b_)],fill=OUT,width=(w+3)*S//2*1)
            d.line([P(a_),P(b_)],fill=col,width=w*S//2)
            if stripe: d.line([P(a_),P(b_)],fill=WHITE,width=S)
        for j in (k,):
            r=w*S//4; d.ellipse([j[0]*S-r,j[1]*S-r,j[0]*S+r,j[1]*S+r],fill=col)
        if isleg:
            d.rectangle([e[0]*S-6*S,e[1]*S-3*S,e[0]*S+14*S,e[1]*S+3*S],fill=SAND,outline=OUT)
        else:
            r=7*S; d.ellipse([e[0]*S-r,e[1]*S-r,e[0]*S+r,e[1]*S+r],fill=SKIN,outline=OUT,width=S)
    # far side first
    limb(hip,ft,TH,fs,SH,DARK,False,True)
    limb(sh,fsh,UA,ffa,FA,DARK,False,False)
    # torso
    d.line([P(hip),P(sh)],fill=OUT,width=40*S//2); d.line([P(hip),P(sh)],fill=WHITE,width=34*S//2)
    hd=(sh[0]+6,sh[1]-20); r=15*S
    d.ellipse([hd[0]*S-r,hd[1]*S-r,hd[0]*S+r,hd[1]*S+r],fill=SKIN,outline=OUT,width=S)
    d.polygon([(hd[0]*S-12*S,hd[1]*S-10*S),(hd[0]*S+4*S,hd[1]*S-24*S),(hd[0]*S+8*S,hd[1]*S-12*S)],fill=WHITE,outline=OUT)
    d.ellipse([hd[0]*S+6*S,hd[1]*S-4*S,hd[0]*S+10*S,hd[1]*S],fill=OUT)  # eye: faces right
    # near side
    limb(hip,nt,TH,ns,SH,LIGHT,True,True)
    limb(sh,nsh,UA,nfa,FA,LIGHT,True,False)
    d.text((ox*S-20,10),lab,fill=(0,0,0))
def bogen(poses,name):
    W=4*200; H=240
    im=Image.new("RGB",(W*S//2*1,H*S//2*1),(255,0,255))
    im=Image.new("RGB",(W*S,H*S),(255,0,255)); d=ImageDraw.Draw(im)
    for i,p in enumerate(poses): figur(d,100+200*i,215,p,"")
    im=im.resize((W*2,H*2),Image.LANCZOS); im.save(out+"/"+name)
bogen(A,"mannequin_A.png"); bogen(B,"mannequin_B.png")
