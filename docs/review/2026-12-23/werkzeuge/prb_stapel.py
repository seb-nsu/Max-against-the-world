#!/usr/bin/env python3
"""Prüfer prb: mehrere Bilder untereinander zu einem (ZIEL EIN1 EIN2 …)."""
import sys
from PIL import Image
b=[Image.open(f) for f in sys.argv[2:]]
w=max(i.width for i in b); h=sum(i.height+6 for i in b)
z=Image.new("RGB",(w,h),(120,20,20)); y=0
for i in b:
    z.paste(i,(0,y)); y+=i.height+6
z.save(sys.argv[1]); print(z.size)
