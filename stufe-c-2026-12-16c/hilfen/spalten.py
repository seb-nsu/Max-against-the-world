import sys
from PIL import Image
import numpy as np
im=Image.open(sys.argv[1]).convert("RGB"); a=np.asarray(im).astype(int)
mag=(a[:,:,0]>200)&(a[:,:,1]<80)&(a[:,:,2]>200)
cnt=(~mag).sum(0)
W=im.width
# split points: minimal count near W/4, W/2, 3W/4
cuts=[0]
for f in (0.25,0.5,0.75):
    c=int(W*f); lo,hi=c-180,c+180
    cuts.append(lo+int(np.argmin(cnt[lo:hi])))
cuts.append(W)
print(cuts,[int(cnt[c]) for c in cuts[1:-1]])
for i in range(4):
    im.crop((cuts[i],0,cuts[i+1],im.height)).save(f"{sys.argv[2]}_{i+1}.png")
