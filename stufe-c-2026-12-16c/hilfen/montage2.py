import sys, numpy as np
from PIL import Image, ImageDraw
out=sys.argv[1]; files=sys.argv[2:10]
W,H=198,223
def key(im):
    a=np.asarray(im.convert("RGB")).astype(int)
    bg=(a[...,0]>170)&(a[...,2]>170)&(a[...,1]<110); fg=~bg
    for y in range(a.shape[0]):
        if fg[y].sum()>0.9*a.shape[1]: fg[y]=False
    return np.dstack([a,np.where(fg,255,0)]).astype(np.uint8), fg
def head(a,fg):
    ys=np.where(fg.any(1))[0]; t=ys.min(); h=ys.max()-t
    dark=(a[...,:3].sum(2)<140)&fg
    reg=dark[t:t+int(h*0.45)]
    rows=np.where(reg.sum(1)>3)[0]
    return rows.max()  # chin (beard bottom) relative to top
raw=[]
for f in files:
    a,fg=key(Image.open(f)); im=Image.fromarray(a,"RGBA"); bb=im.getbbox()
    a=np.asarray(im.crop(bb)); fg=a[...,3]>0
    raw.append((Image.fromarray(a),head(a,fg)))
target=raw[0][1]*0.19*1.0
ref=raw[0][1]
frames=[]
for i,(im,hh) in enumerate(raw):
    sc=[202,194,202,202,202,196,202,202][i]/im.height
    im=im.resize((round(im.width*sc),round(im.height*sc)),Image.LANCZOS)
    a=np.asarray(im).copy(); a[...,3]=np.where(a[...,3]>128,255,0); im=Image.fromarray(a)
    al=a[...,3]>0
    top=al[:int(al.shape[0]*0.12)]; cx=np.where(top.any(0))[0].mean()   # crest centre
    print(i,"scale %.3f"%sc,"head %d"%(hh*sc),im.size)
    frames.append((im,cx))
lift={3:5,7:5}
cells=[];feet=[]
for i,(im,cx) in enumerate(frames):
    c=Image.new("RGBA",(W,H),(0,0,0,0))
    x=int(round(W*0.58-cx)); y=H-4-im.height-lift.get(i,0)
    c.paste(im,(x,y),im); cells.append(c)
sheet=Image.new("RGBA",(W*8,H)); [sheet.paste(c,(i*W,0)) for i,c in enumerate(cells)]
sheet.save(out+"/losrennen_8_bogen_v2.png")
for i,c in enumerate(cells):
    a=np.asarray(c)[...,3]>0; ys=np.where(a.any(1))[0]
    gb=np.where(a[H-8:H-3].any(0))[0]
    print(i,"top",ys.min(),"bottom",ys.max(),"ground_x",(gb.min(),gb.max()) if len(gb) else None)
# moving previews
def lauf(speed,name):
    bw=900; fr=[]
    for k in range(24):
        bgi=Image.new("RGBA",(bw,H+20),(120,170,110,255)); d=ImageDraw.Draw(bgi)
        d.rectangle([0,H-4,bw,H+20],fill=(170,140,90,255))
        for m in range(0,bw,50): d.line([m,H-4,m,H+20],fill=(140,110,70,255))
        x=int(20+speed*0.1*k)
        if x>bw-W: break
        bgi.alpha_composite(cells[k%8],(x,0))
        fr.append(bgi.convert("RGB"))
    fr[0].save(out+"/"+name,save_all=True,append_images=fr[1:],duration=100,loop=0)
lauf(260,"lauf_260.gif"); lauf(520,"lauf_520.gif")

