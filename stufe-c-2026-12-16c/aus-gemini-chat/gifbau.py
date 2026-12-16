import numpy as np
from PIL import Image, ImageSequence, ImageDraw
P=r"C:\Users\sebgr\AppData\Local\Temp\claude\s\797169867319\scratchpad"
im=Image.open(P+r"\gif\gemini.gif")
fr=[f.convert("RGB") for f in ImageSequence.Iterator(im)][10:20]
sheet=Image.open(r"E:\Claude\Spiele-Basis\projekte\max-against-the-world\game\grafik\figuren\leonidas.png").convert("RGBA")
W,H,C=198,223,56
# palette from existing run frames 17-20
cols=[]
for i in range(17,21):
    c=np.asarray(sheet.crop(((i%C)*W,(i//C)*H,(i%C)*W+W,(i//C)*H+H)))
    cols.append(c[c[...,3]>0][:,:3])
cols=np.concatenate(cols)
pal=Image.fromarray(cols.reshape(1,-1,3).astype(np.uint8)).quantize(48)
SC=0.64
cells=[]; info=[]
for k,f in enumerate(fr):
    a=np.asarray(f).astype(int)
    bg=(a[...,0]>150)&(a[...,2]>150)&(a[...,1]<130)
    rgba=np.dstack([a,np.where(bg,0,255)]).astype(np.uint8)
    img=Image.fromarray(rgba,"RGBA")
    img=img.resize((round(img.width*SC),round(img.height*SC)),Image.LANCZOS)
    b=np.asarray(img).copy(); al=b[...,3]>140
    rgb=Image.fromarray(b[...,:3]).quantize(palette=pal,dither=Image.Dither.NONE).convert("RGB")
    out=np.dstack([np.asarray(rgb),np.where(al,255,0)]).astype(np.uint8)
    img=Image.fromarray(out,"RGBA")
    # crest x anchor (fixed in source) -> constant offset
    cell=Image.new("RGBA",(W,H),(0,0,0,0))
    ox=int(W*0.58-327*SC); oy=H-4-int(351*SC)
    cell.alpha_composite(img.crop((0,0,img.width,img.height)), (0,0)) if False else cell.paste(img,(ox,oy),img)
    cells.append(cell)
    c=np.asarray(cell)[...,3]>0; ys=np.where(c.any(1))[0]; gb=np.where(c[ys.max()-3:ys.max()+1].any(0))[0]
    info.append((ys.min(),ys.max(),gb.min(),gb.max()))
for i,x in enumerate(info): print(i,x)
s=Image.new("RGBA",(W*10,H)); [s.paste(c,(i*W,0)) for i,c in enumerate(cells)]
s.save(P+r"\gemini_chat_10_bogen.png")
def lauf(speed,ms,name):
    bw=900; out=[]
    for k in range(40):
        x=int(20+speed*ms/1000*k)
        if x>bw-W: break
        b=Image.new("RGBA",(bw,H+20),(120,170,110,255)); d=ImageDraw.Draw(b)
        d.rectangle([0,H-4,bw,H+20],fill=(170,140,90,255))
        for m in range(0,bw,50): d.line([m,H-4,m,H+20],fill=(140,110,70,255))
        b.alpha_composite(cells[k%10],(x,0)); out.append(b.convert("RGB"))
    out[0].save(P+"\\"+name,save_all=True,append_images=out[1:],duration=ms,loop=0)
big=[]
for c in cells:
    b=Image.new("RGBA",(W,H),(90,140,90,255)); b.alpha_composite(c); big.append(b.resize((W*2,H*2),Image.NEAREST).convert("RGB"))
big[0].save(P+r"\gemini_chat_10_stand.gif",save_all=True,append_images=big[1:],duration=100,loop=0)
import sys
sp=float(sys.argv[1]); lauf(sp,100,"gemini_chat_lauf_100ms.gif"); lauf(260,int(round(100*sp/260)),"gemini_chat_lauf_260.gif")
