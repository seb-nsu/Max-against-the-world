"""Zellen aus jedem Git-Stand"""
import functools, io, json, os, subprocess
from PIL import Image
REPO=os.environ.get('CQ_REPO','..'); NEU='f43a7c24'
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
