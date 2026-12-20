"""GIF-Überarbeitung Block 1 (Liste Nr. 1–11 aus gif-vorlagen-2026-12-20/liste.md): Animationen aus Sebastians
Gemini-Chat-GIFs vom 20.12.2026, eingepasst mit g1_quellen.py (Farben wie im GIF, nur Magenta-Saum und Krümel weg,
Außenkontur in der Konturfarbe des Stands).

Wird von stufe_c.py geladen; Nummern 93001–93011 = Listennummer + 93000, damit sie nach allen anderen laufen.
"""
import numpy as np

import gif_einpassen as gif  # noqa: E402
from g1_quellen import AUFTRAEGE  # noqa: E402
from stufe_c import bogen, anhaengen  # noqa: F401
from stufe_c_finale import _breiter_bis, _hoeher  # noqa: E402


def _ersetzen(b, an, neue):
    """Alle Bilder der Animation durch neue ersetzen (alte Zellen werden frei); Folge = neue Bilder der Reihe nach."""
    a = b.anim(an)
    leer = np.zeros((b.H, b.W, 4), np.uint8)
    for i in range(a["bilder"]):
        b.put(an, i, leer)
    a["bilder"] = 0
    idx = anhaengen(b, an, neue)
    a["folge"] = list(idx)
    return idx


def _zellen(name, nummern, mindest=8, fid=None):
    """GIF-Zellen aus g1_<name>: Bogen wie im Auftrag erweitern, Krümel weg, Außenkontur wie der Stand."""
    _, fid0, bezug, _, oben, seite, _, _ = AUFTRAEGE[name]
    fid = fid or fid0
    b = bogen(fid)
    _hoeher(b, oben - (b.H - _basis_h(fid)))
    _breiter_bis(b, _basis_w(fid) + 2 * seite)
    rf = gif.randfarbe(b.get(*bezug))
    q = gif.streifen(f"g1_{name}", _basis_w(fid) + 2 * seite)
    aus = []
    for i in nummern:
        c = gif.kleinteile_weg(q[i].copy(), mindest)
        c = gif.saum(c, rf, np.ones(c.shape[:2], bool))
        z = np.zeros((b.H, b.W, 4), np.uint8)
        y0, x0 = b.H - c.shape[0], (b.W - c.shape[1]) // 2
        z[y0:, x0:x0 + c.shape[1]] = c
        aus.append(z)
    return aus


_BASIS_MASSE = {}


def _basis(fid):
    if fid not in _BASIS_MASSE:
        from g1_quellen import basis_zelle
        _BASIS_MASSE[fid] = basis_zelle(fid, "idle", 0).shape[:2]
    return _BASIS_MASSE[fid]


def _basis_h(fid):
    return _basis(fid)[0]


def _basis_w(fid):
    return _basis(fid)[1]


def nr_93001():
    """Nr. 1 archimedes kopf_kratzen (17 Stellen): vorher 2 Bilder, die Hand sprang an den Kopf und er drehte sich
    dabei um. Jetzt aus dem GIF: Gemini beginnt aufrecht (Bild 0–7, anders als der gebeugte Stand) und endet gebeugt
    wie der Stand (Bild 29). Deshalb läuft die Folge von 29 rückwärts bis 13 (Hand hoch, kratzen) und wieder vor bis
    29 (weiter kratzen, Hand zurück an den Zirkel): Anfang und Ende passen zum Stand, die aufrechten Bilder fallen weg."""
    b = bogen("archimedes")
    neu = _ersetzen(b, "kopf_kratzen", _zellen("archimedes_kratzen", range(13, 30)))
    a = b.anim("kopf_kratzen")
    a["ms"] = 100
    a["folge"] = neu[::-1] + neu[1:]


def _alle(name, an, ms=100, nummern=range(30), folge=None, fid=None):
    """Animation aus den GIF-Bildern nummern; folge in GIF-Nummern (Standard: nummern der Reihe nach)."""
    fid = fid or AUFTRAEGE[name][1]
    b = bogen(fid)
    nummern = list(nummern)
    neu = _ersetzen(b, an, _zellen(name, nummern, fid=fid))
    a = b.anim(an)
    a["ms"] = ms
    a["folge"] = [neu[nummern.index(k)] for k in (folge or nummern)]
    return neu


def _schale_am_rand_weg(c):
    """Nur die Figur und eine ganze Bananenschale behalten: die Schale fällt weg, sobald sie den Zellrand berührt
    (fliegt aus dem Bild), ebenso Umriss-Reste und Schwindel-Sternchen."""
    from scipy import ndimage
    m = c[..., 3] > 0
    lab, n = ndimage.label(m, structure=np.ones((3, 3), bool))
    if n < 2:
        return c
    g = ndimage.sum(m, lab, range(1, n + 1))
    figur_k = 1 + int(np.argmax(g))
    r, gg, bl = (c[..., k].astype(int) for k in range(3))
    gelb = m & (r > 150) & (gg > 110) & (bl < 90) & (r - bl > 100)
    rand = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]])))
    for k in range(1, n + 1):
        teil = lab == k
        schale = (gelb & teil).sum() > 0.3 * teil.sum() and teil.sum() >= 60 and k not in rand
        if k != figur_k and not schale:
            c[teil] = 0
    return c


def nr_93002():
    """Nr. 2 archimedes_handtuch heureka_posen: vorher 4 Posen, Jubel -> Losrennen sprang. Jetzt aus dem GIF:
    gebeugt mit Zirkel, Freudensprung mit hochgerissenen Armen, Landung in der Hocke (Bild 0–14). Den Lauf des GIFs
    (ab Bild 19) lassen wir weg: danach spricht er 0130 im Stand und rennt erst dann mit „heureka“ los."""
    _alle("archimedes_heureka", "heureka_posen", nummern=range(15))


def nr_93003():
    """Nr. 3 beamter_1 gaehnen (11 Stellen): vorher 2 Posen. Jetzt Hand zum Mund, gähnen, zurück zur Rolle.
    Die Sandalen bleiben braun wie im GIF (blaugrau umgefärbt sahen sie wie Klumpen aus)."""
    _alle("beamter_gaehnen", "gaehnen")


def nr_93004():
    """Nr. 4 dr_werbepause sprung (vom Podest): vorher 4 Posen, ruckte. Jetzt in die Knie, Sprung, Landung
    (Bild 0–21); ab Bild 22 senkt das GIF das Megafon, das passt nicht zum Stand danach."""
    _alle("werbepause_sprung", "sprung", nummern=range(22))


def nr_93005():
    """Nr. 5 dr_werbepause rennen: vorher 4 Posen zu 150 ms, Lauf hakte. Jetzt ein ganzer Doppelschritt aus dem
    GIF (Bild 11–21, Bild 22 gleicht Bild 11 wieder) zu 80 ms."""
    _alle("werbepause_rennen", "rennen", 80, nummern=range(11, 22))


def nr_93006():
    """Nr. 6 dr_werbepause ausrutschen (Bananenschale): vorher 3 Posen ohne Zwischenbild. Jetzt tritt er auf die
    Schale, rutscht weg, fliegt und landet flach auf dem Rücken. Die Schale fliegt mit, solange sie in der Zelle ist."""
    b = bogen("dr_werbepause")
    neu = _alle("werbepause_ausrutschen", "ausrutschen")
    for i in neu:
        b.put("ausrutschen", i, _schale_am_rand_weg(b.get("ausrutschen", i)))


def nr_93007():
    """Nr. 7 gepard rennen: Galopp vorher 4 Bilder, Beine sprangen. Jetzt ein ganzer Galoppsprung aus dem GIF
    (Bild 5–12, Bild 13 gleicht Bild 5) zu 50 ms."""
    _alle("gepard_rennen", "rennen", 50, nummern=range(5, 13))


def nr_93008():
    """Nr. 8 gepard hinlegen: Sitzen -> Liegen vorher in 4 Posen."""
    _alle("gepard_hinlegen", "hinlegen")


def nr_93009():
    """Nr. 9 goblin_1 pickel (Schleife): Spitzhacke schwingen vorher in 3 Posen. Jetzt ausholen über den Kopf,
    zuschlagen, im Stein ruckeln (Bild 1–17), Hacke wieder hoch (Bild 12 rückwärts bis 2)."""
    _alle("goblin_pickel", "pickel", nummern=range(1, 18), folge=list(range(1, 18)) + list(range(12, 1, -1)))


def nr_93010():
    """Nr. 10 hausmeister und modell_0815 wischen (Schleife, gleiche Grafik): vorher 3 Bilder. Jetzt aus dem GIF:
    Mopp aus dem Stand nach vorn schieben und wischen (Bild 6–21), dann zurück zum aufrechten Mopp (12 bis 7)."""
    for fid in ("hausmeister", "modell_0815"):
        _alle("hausmeister_wischen", "wischen", nummern=range(6, 22), folge=list(range(6, 22)) + list(range(12, 6, -1)),
              fid=fid)


def nr_93011():
    """Nr. 11 hofkater abziehen (vor 0290): vorher 4 Posen. Jetzt aus dem GIF: Schwanz holt aus, er steht auf,
    Schwanz hoch (Bild 0–12), bleibt kurz stehen und setzt sich wieder (rückwärts). Das Weggehen danach ist
    „weggehen“."""
    _alle("hofkater_abziehen", "abziehen", nummern=range(13), folge=list(range(13)) + [12] * 8 + list(range(11, -1, -1)))
