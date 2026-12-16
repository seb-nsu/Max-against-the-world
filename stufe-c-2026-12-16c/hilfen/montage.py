import sys, numpy as np
from PIL import Image
out=sys.argv[1]; files=sys.argv[2:10]; orig=sys.argv[10]
def key(im):
    a=np.asarray(im.convert("RGB")).astype(int)
    r,g,b=a[...,0],a[...,1],a[...,2]
    bg=(r>170)&(b>170)&(g<110)
    fg=~bg
    # remove full-width ground lines
    for y in range(a.shape[0]):
        if fg[y].sum()>0.9*a.shape[1]: fg[y]=False
    rgba=np.dstack([a,np.where(fg,255,0)]).astype(np.uint8)
    return Image.fromarray(rgba,"RGBA"), fg
def crestw(fg):
    ys=np.where(fg.any(1))[0]; t=ys.min(); H=ys.max()-t
    band=fg[t:t+int(H*0.12)]
    xs=np.where(band.any(0))[0]; return xs.max()-xs.min(), H
# original frame height
oi=Image.open(orig).convert("RGBA"); W,H,C=198,223,56
o0=np.asarray(oi.crop(((17%C)*W,(17//C)*H,(17%C)*W+W,(17//C)*H+H)))[...,3]>0
ys=np.where(o0.any(1))[0]; xs=np.where(o0[ys.min():ys.min()+int((ys.max()-ys.min())*0.12)].any(0))[0]
ocw=xs.max()-xs.min()
print("orig crest w",ocw,"h",ys.max()-ys.min())
frames=[]
for i,f in enumerate(files):
    im,fg=key(Image.open(f)); cw,h=crestw(fg)
    sc=ocw/cw*0.9
    bb=im.getbbox(); im=im.crop(bb)
    im=im.resize((max(1,round(im.width*sc)),max(1,round(im.height*sc))),Image.LANCZOS)
    a=np.asarray(im).copy(); a[...,3]=np.where(a[...,3]>128,255,0); im=Image.fromarray(a)
    # x anchor: centroid of top 35% rows
    al=a[...,3]>0; top=al[:int(al.shape[0]*0.35)]
    cx=np.where(top.any(0))[0].mean()
    print(i,f.split("\\")[-1],"scale %.3f"%sc,im.size)
    frames.append((im,cx))
lift={3:6,7:6}
cells=[]
for i,(im,cx) in enumerate(frames):
    c=Image.new("RGBA",(W,H),(0,0,0,0))
    x=int(W*0.55-cx); y=max(0,H-4-im.height-lift.get(i,0))
    c.alpha_composite(im,(max(-1000,x),y)) if x>=0 else c.paste(im,(x,y),im)
    cells.append(c)
sheet=Image.new("RGBA",(W*8,H)); [sheet.paste(c,(i*W,0)) for i,c in enumerate(cells)]
sheet.save(out+"/losrennen_8_bogen.png")
big=[]
for c in cells:
    bgc=Image.new("RGBA",(W,H),(90,140,90,255)); bgc.alpha_composite(c); big.append(bgc.resize((W*2,H*2),Image.NEAREST).convert("RGB"))
big[0].save(out+"/losrennen_8_vorschau.gif",save_all=True,append_images=big[1:],duration=100,loop=0)
strip=Image.new("RGB",(W*2*8,H*2),(90,140,90)); [strip.paste(b,(i*W*2,0)) for i,b in enumerate(big)]
strip.save(out+"/losrennen_8_streifen.png")
