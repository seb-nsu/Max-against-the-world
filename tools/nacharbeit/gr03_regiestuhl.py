"""R6-GR-03 (Fable-Review 23.12.): Regiestuhl im Werbespot-Set von etwa 150 auf etwa 105 px.

Schneidet den Stuhl samt Schatten aus beiden Hintergründen (mit und ohne Sessel) aus, füllt Wand und
Boden zeilenweise mit der Farbe daneben (Streifen sind waagrecht), setzt den Stuhl um 0,7 verkleinert
auf denselben Fußpunkt (Farben auf die eigene Palette des Stuhls) und legt die Filmklappe wieder obenauf.
Wiederholbar: Ist der Stuhl schon klein, bleibt das Bild unverändert.

    python3 tools/nacharbeit/gr03_regiestuhl.py
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
F=0.7
def bearbeite(pfad, aus):
    im=np.array(Image.open(pfad).convert('RGB')).astype(int)
    x0,y0,x1,y1=326,160,474,322
    bg=im.copy()
    WAND=273
    for y in range(y0,y1):
        reihe=np.concatenate([im[y,300:326],im[y,474:500]]) if y<WAND else im[y,296:326]
        bg[y,x0:x1]=np.median(reihe,axis=0).astype(int)
    # Klappe behalten
    kl=(slice(276,340),slice(461,522))
    diff=np.abs(im-bg).sum(2)
    maske=np.zeros(im.shape[:2],bool); maske[y0:y1,x0:x1]=diff[y0:y1,x0:x1]>25
    maske[276:340,461:522]=False
    # Kante Wand/Boden (leicht schräg) gehört nicht zum Stuhl
    for y in range(266,282):
        for yy in range(y-3,y+4):
            ref=np.median(im[yy,296:326],axis=0)
            nah=np.abs(im[y,x0:x1]-ref).sum(1)<40
            maske[y,x0:x1]&=~nah
            bg[y,x0:x1][nah]=im[y,x0:x1][nah]
    # Stuhl ausschneiden (RGBA)
    zeilen=np.where(maske[y0:y1,x0:x1].any(1))[0]
    if zeilen.size==0 or zeilen[-1]-zeilen[0]<130:
        print(pfad,'unverändert'); return
    rgba=np.zeros((y1-y0,x1-x0,4),np.uint8)
    rgba[...,:3]=im[y0:y1,x0:x1]; rgba[...,3]=maske[y0:y1,x0:x1]*255
    st=Image.fromarray(rgba)
    w,h=st.size; nw,nh=round(w*F),round(h*F)
    klein=st.resize((nw,nh),Image.LANCZOS)
    k=np.array(klein).astype(int)
    pal=rgba[...,:3][maske[y0:y1,x0:x1]].reshape(-1,3)
    pal=np.unique(pal,axis=0)
    a=k[...,3]>110
    flach=k[...,:3][a]
    idx=((flach[:,None,:]-pal[None,:,:])**2).sum(2).argmin(1)
    k2=np.zeros_like(k); k2[...,:3][a]=pal[idx]; k2[...,3][a]=255
    out=im.copy()
    out[maske]=bg[maske]
    # Fußpunkt: unten mittig bleibt
    fx=411; fy=y1
    px,py=fx-nw//2, fy-nh
    reg=out[py:py+nh,px:px+nw]
    m=k2[...,3]>0
    reg[m]=k2[...,:3][m]
    # Klappe wieder obenauf (Original)
    orig=im
    out[276:340,461:522]=np.where(diff[276:340,461:522,None]>60, orig[276:340,461:522], out[276:340,461:522])
    Image.fromarray(out.astype(np.uint8)).save(aus)
    print(pfad,'Stuhl',h,'->',nh)
R=Path(__file__).resolve().parents[2]/'game/grafik/hintergruende'
for p in sys.argv[1:] or [R/'w4_bg_werbespot_set_v01.png', R/'w4_bg_werbespot_set_leer_v01.png']:
    bearbeite(str(p),str(p))
