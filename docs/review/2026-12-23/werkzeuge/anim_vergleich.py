#!/usr/bin/env python3
"""Animationen eines Zweigs gegen main vergleichen (Review 23.12.2026, nur lesen).

  python3 anim_vergleich.py liste REF                      geänderte und neue Animationen je Figur (REF z. B. pr/148)
  python3 anim_vergleich.py bogen REF FIGUR ANIM ZIEL.png  Kontaktbogen: oben main, unten REF, jedes Bild der Folge, 2-fach
  python3 anim_vergleich.py gif REF FIGUR ANIM ZIEL.gif    GIF in Spieltempo: links main, rechts REF, 3-fach
  python3 anim_vergleich.py masse REF FIGUR                Zellgröße, Fußlinie und sichtbare Höhe je Animation (main und REF)

Liest game/daten/figuren/<figur>.json und game/grafik/figuren/<figur>.png direkt aus Git (git show),
es wird nichts ausgecheckt. REF "main" allein zeigt den Stand auf main.
Blattaufbau: Zellen der Größe bild=[b,h] in "spalten" Spalten; Bild i einer Animation = von + folge[i].
"""
import functools
import io
import json
import subprocess
import sys

from PIL import Image

REPO = subprocess.run(["git", "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
MAIN = "origin/main"


def zeig(ref, pfad):
    r = subprocess.run(["git", "-C", REPO, "show", f"{ref}:{pfad}"], capture_output=True)
    return r.stdout if r.returncode == 0 else None


@functools.lru_cache(maxsize=None)
def daten(ref, figur):
    roh = zeig(ref, f"game/daten/figuren/{figur}.json")
    return json.loads(roh) if roh else None


@functools.lru_cache(maxsize=None)
def blatt(ref, figur):
    roh = zeig(ref, f"game/grafik/figuren/{figur}.png")
    return Image.open(io.BytesIO(roh)).convert("RGBA") if roh else None


def bilder(ref, figur, anim):
    d, b = daten(ref, figur), blatt(ref, figur)
    if not d or not b or anim not in d["animationen"]:
        return [], 100, None
    a = d["animationen"][anim]
    w, h = d["bild"]
    sp = d.get("spalten") or max(1, b.width // w)
    folge = a.get("folge") or list(range(a["bilder"]))
    aus = []
    for i in folge:
        n = a["von"] + i
        x, y = (n % sp) * w, (n // sp) * h
        aus.append(b.crop((x, y, x + w, y + h)))
    return aus, a.get("ms", 100), a


def _inhalt(im):
    k = im.getbbox()
    if not k:
        return None
    # Lage relativ zur Fußmitte der Zelle, damit ein verschobener Inhalt auffällt
    return (k[0] - im.width // 2, im.height - k[3], im.crop(k).tobytes())


def geaendert_liste(ref):
    """{blatt: [(art, animation, text)]} mit art NEU, GEÄNDERT oder ENTFERNT; "_zelle" trägt die Zellenänderung."""
    namen = subprocess.run(["git", "-C", REPO, "diff", "--name-only", f"{MAIN}...{ref}"],
                           capture_output=True, text=True).stdout.split()
    figuren = sorted({n.split("/")[-1].rsplit(".", 1)[0] for n in namen
                      if n.startswith(("game/daten/figuren/", "game/grafik/figuren/")) and n.endswith((".json", ".png"))})
    aus = {}
    for f in figuren:
        alt, neu = daten(MAIN, f), daten(ref, f)
        if not neu:
            continue
        zeilen = []
        if alt and alt["bild"] != neu["bild"]:
            zeilen.append(("ZELLE", "_zelle", f"  ZELLE {alt['bild']} -> {neu['bild']}"))
        for name, a in neu["animationen"].items():
            v = (alt or {}).get("animationen", {}).get(name)
            ba, _, _ = bilder(MAIN, f, name) if v else ([], 0, None)
            bn, _, _ = bilder(ref, f, name)
            # Inhalt vergleichen, nicht die Zelle: Ist nur die Zelle größer geworden (Rand dazu), gilt das als gleich.
            gleich = v is not None and len(ba) == len(bn) and all(
                _inhalt(x) == _inhalt(y) for x, y in zip(ba, bn)) and v.get("ms") == a.get("ms")
            if v is None:
                zeilen.append(("NEU", name, f"  NEU      {name}: {len(bn)} Bilder der Folge, {a.get('bilder')} Zellen, {a.get('ms')} ms, Schleife {a.get('schleife')}"))
            elif not gleich:
                zeilen.append(("GEÄNDERT", name, f"  GEÄNDERT {name}: Folge {len(ba)} -> {len(bn)} Bilder, Zellen {v.get('bilder')} -> {a.get('bilder')}, ms {v.get('ms')} -> {a.get('ms')}"))
        for name in (alt or {}).get("animationen", {}):
            if name not in neu["animationen"]:
                zeilen.append(("ENTFERNT", name, f"  ENTFERNT {name}"))
        if zeilen:
            aus[f] = zeilen
    return aus


def geaendert(ref):
    for f, zeilen in geaendert_liste(ref).items():
        print(f)
        print("\n".join(z[2] for z in zeilen))


def _kasten(im, skala, grund=(60, 60, 70, 255)):
    k = Image.new("RGBA", im.size, grund)
    k.alpha_composite(im)
    return k.resize((im.width * skala, im.height * skala), Image.NEAREST)


def bogen(ref, figur, anim, ziel, skala=2):
    reihen = [r for r in (bilder(MAIN, figur, anim)[0], bilder(ref, figur, anim)[0]) if r]
    if not reihen:
        print("nichts gefunden")
        return 1
    breite = max(sum(b.width for b in r) for r in reihen) * skala
    hoehe = sum(r[0].height for r in reihen) * skala
    aus = Image.new("RGBA", (breite, hoehe), (30, 30, 30, 255))
    y = 0
    for r in reihen:
        x = 0
        for i, b in enumerate(r):
            aus.alpha_composite(_kasten(b, skala, (60, 60, 70, 255) if i % 2 else (75, 75, 85, 255)), (x, y))
            x += b.width * skala
        y += r[0].height * skala
    aus.convert("RGB").save(ziel)
    print(ziel, aus.size, "Reihen:", len(reihen), "(oben main, unten", ref + ")" if len(reihen) == 2 else "(nur eine Fassung)")
    return 0


def gif(ref, figur, anim, ziel, skala=3):
    alt, ms_a, _ = bilder(MAIN, figur, anim)
    neu, ms_n, a = bilder(ref, figur, anim)
    if not neu:
        print("nichts gefunden")
        return 1
    # gemeinsame Zeitachse in 10-ms-Schritten, damit beide Seiten ihr eigenes Tempo behalten
    dauer_a, dauer_n = len(alt) * ms_a, len(neu) * ms_n
    ende = max(dauer_a, dauer_n) + 600
    schritt = max(10, min(ms_a or ms_n, ms_n) // 1 // 10 * 10)
    frames = []
    wa, ha = (alt[0].size if alt else (0, 0))
    wn, hn = neu[0].size
    for t in range(0, ende, schritt):
        bild = Image.new("RGBA", ((wa + wn + 8) * skala, max(ha, hn) * skala), (60, 60, 70, 255))
        if alt:
            i = min(len(alt) - 1, t // ms_a) if not a.get("schleife") else (t // ms_a) % len(alt)
            bild.alpha_composite(_kasten(alt[i], skala), (0, (max(ha, hn) - ha) * skala))
        j = min(len(neu) - 1, t // ms_n) if not a.get("schleife") else (t // ms_n) % len(neu)
        bild.alpha_composite(_kasten(neu[j], skala), ((wa + 8) * skala, (max(ha, hn) - hn) * skala))
        frames.append(bild.convert("P", palette=Image.ADAPTIVE, colors=64))
    frames[0].save(ziel, save_all=True, append_images=frames[1:], duration=schritt, loop=0)
    print(ziel, "main", len(alt), "Bilder zu", ms_a, "ms | neu", len(neu), "Bilder zu", ms_n, "ms")
    return 0


def masse(ref, figur):
    for r in ([MAIN] if ref == "main" else [MAIN, ref]):
        d = daten(r, figur)
        if not d:
            print(r, "fehlt")
            continue
        print(r, "Zelle", d["bild"])
        for name in d["animationen"]:
            bs, ms, a = bilder(r, figur, name)
            kaesten = [b.getbbox() for b in bs if b.getbbox()]
            if not kaesten:
                continue
            oben, unten = min(k[1] for k in kaesten), max(k[3] for k in kaesten)
            hoehen = [k[3] - k[1] for k in kaesten]
            breiten = [k[2] - k[0] for k in kaesten]
            print(f"  {name:28s} Bilder {len(bs):3d}  Höhe {min(hoehen):3d}–{max(hoehen):3d}  Breite {min(breiten):3d}–{max(breiten):3d}  "
                  f"oben {oben:3d}  Fußlinie {min(k[3] for k in kaesten):3d}–{unten:3d}  links {min(k[0] for k in kaesten):3d}–{max(k[0] for k in kaesten):3d}")


def main(a):
    if len(a) < 2:
        print(__doc__)
        return 2
    ref = MAIN if a[1] == "main" else a[1]
    if a[0] == "liste":
        return geaendert(ref)
    if a[0] == "bogen":
        return bogen(ref, a[2], a[3], a[4])
    if a[0] == "gif":
        return gif(ref, a[2], a[3], a[4])
    if a[0] == "masse":
        return masse(a[1], a[2])
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]) or 0)
