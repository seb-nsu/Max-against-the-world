"""Zellen aus jedem Git-Stand"""
import functools, io, json, os, subprocess, hashlib
from PIL import Image
import numpy as np
REPO=os.environ.get('CQ_REPO','..')
NEU='94c069bf'
@functools.lru_cache(maxsize=None)
def baum(ref):
    out=subprocess.run(['git','-C',REPO,'ls-tree','-r',ref,'game/daten/figuren','game/grafik/figuren'],capture_output=True,text=True).stdout
    return {l.split('\t')[1]:l.split()[2] for l in out.splitlines()}
@functools.lru_cache(maxsize=None)
def _blob(sha): return subprocess.run(['git','-C',REPO,'cat-file','blob',sha],capture_output=True).stdout
def daten(ref,fig):
    s=baum(ref).get(f'game/daten/figuren/{fig}.json'); return json.loads(_blob(s)) if s else None
@functools.lru_cache(maxsize=4)
def _bild(sha): return Image.open(io.BytesIO(_blob(sha))).convert('RGBA')
def blatt(ref,fig):
    s=baum(ref).get(f'game/grafik/figuren/{fig}.png'); return _bild(s) if s else None
def zelle(ref,fig,n,d=None):
    d=d or daten(ref,fig); b=blatt(ref,fig); w,h=d['bild']; sp=d.get('spalten') or b.width//w
    x,y=(n%sp)*w,(n//sp)*h; return b.crop((x,y,x+w,y+h))
def anim(ref,fig,name):
    d=daten(ref,fig)
    if not d or name not in d['animationen']: return None
    a=d['animationen'][name]; folge=a.get('folge') or list(range(a['bilder']))
    z={i:zelle(ref,fig,a['von']+i,d) for i in dict.fromkeys(folge)}
    return {'a':a,'folge':folge,'zellen':z,'bild':d['bild'],'ms':a['ms'],'schleife':a.get('schleife',True)}
def sig(im):
    k=im.getchannel('A').getbbox()
    if not k: return 'leer'
    a=np.array(im.crop(k)); a[a[...,3]==0]=0
    return hashlib.md5(a.tobytes()).hexdigest()[:12]+f'@{2*k[0]-im.width},{im.height-k[3]},{k[2]-k[0]}'
def fp(A,tempo=False):
    s=[sig(A['zellen'][i]) for i in A['folge']] if tempo else [sig(z) for z in A['zellen'].values()]
    return hashlib.md5(json.dumps([s,A['ms'] if tempo else 0]).encode()).hexdigest()[:8]
