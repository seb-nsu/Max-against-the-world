"""Meshy-Text-zu-Bewegung im Swift-Modus liefert nur ein Skelett (BVH). Zwei Schritte:
1) Blender: Knochenlagen je Bild als JSON
   blender -b --python t2m_bvh_strich.py -- clip.bvh ziel.json schritt
   (auch clip.fbx: Meshy Prime und Bibliotheks-Clips; dort zählen die Gelenke, nicht die Knochenspitzen)
2) Python: Strichmännchen in der Seitenansicht (naher Arm/naher Fuß dunkel, ferner hell), Übersicht und Einzelbilder
   py -3 t2m_bvh_strich.py zeichnen ziel.json ordner [spiegeln]
Die Bilder dienen als Haltungsvorlage für gemalte Zwischenposen (Gemini), das Aussehen bleibt gemalt."""
import sys, json

if sys.argv[1] != "zeichnen":
    import bpy
    argv = sys.argv[sys.argv.index("--") + 1:]
    bvh, ziel, schritt = argv[0], argv[1], int(argv[2])
    bpy.ops.wm.read_factory_settings(use_empty=True)
    fbx = bvh.lower().endswith(".fbx")
    if fbx:
        bpy.ops.import_scene.fbx(filepath=bvh)
    else:
        bpy.ops.import_anim.bvh(filepath=bvh, update_scene_fps=True, update_scene_duration=True)
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    act = arm.animation_data.action
    f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
    sc = bpy.context.scene
    bilder = []
    for f in range(f0, f1 + 1, schritt):
        sc.frame_set(f)
        bilder.append({b.name: [list(arm.matrix_world @ b.head), list(arm.matrix_world @ b.tail)] for b in arm.pose.bones})
    json.dump({"knochen": [[b.name, b.parent.name if b.parent else None] for b in arm.pose.bones], "bilder": bilder,
               "gelenke": fbx}, open(ziel, "w"))
    print("FERTIG", len(bilder), f0, f1)
else:
    from pathlib import Path
    from PIL import Image, ImageDraw
    import numpy as np
    d = json.load(open(sys.argv[2])); aus = Path(sys.argv[3]); aus.mkdir(parents=True, exist_ok=True)
    spiegeln = len(sys.argv) > 4
    # Seitenname: BVH „LeftArm“, FBX (Meshy Prime) „L_Shoulder“
    def seite_von(n):
        n = n.lower()
        return "left" if ("left" in n or n.startswith("l_")) else ("right" if ("right" in n or n.startswith("r_")) else "")
    b0 = d["bilder"][0]
    def finde(*namen):
        for n in b0:
            if all(s.lower() in n.lower() for s in namen):
                return n
    ls = finde("left", "arm") or finde("l_shoulder") or finde("l", "shoulder")
    rs = finde("right", "arm") or finde("r_shoulder") or finde("r", "shoulder")
    hoch = 2   # Blender importiert BVH und FBX mit Z nach oben
    quer = np.abs(np.array(b0[ls][0]) - np.array(b0[rs][0])); quer[hoch] = -1
    tiefe = int(np.argmax(quer)); seite = 3 - hoch - tiefe
    # Becken je Bild in die Mitte (Clips mit Weg, etwa Ausrutschen nach Anlauf), Größe aus dem Ausschlag um das Becken
    becken = finde("hips") or finde("pelvis") or next(iter(b0))
    mitte = [b[becken][0][seite] for b in d["bilder"]]
    rel = np.array([[p_[seite] - mitte[i], p_[hoch]] for i, b in enumerate(d["bilder"]) for k in b.values() for p_ in k])
    lo, hi = rel.min(0), rel.max(0); gr = max(hi[1] - lo[1], hi[0] - lo[0]) * 1.1
    # Blickrichtung aus den Füßen (Ferse zur Spitze); Ziel ist Blick nach rechts
    eltern = dict(d["knochen"])
    # FBX von Meshy Prime: Knochen heißen nach Gelenken (L_Knee …), ihre Spitzen zeigen nicht zum Kind.
    # Dann Linien von Gelenk zu Gelenk (Elternknochen zum Kind) statt Kopf zu Spitze.
    gelenke = d.get("gelenke", False) or any(n.startswith(("L_", "R_")) for n in b0)
    if gelenke:
        fuss = [n for n in b0 if n.lower().endswith("foot") or n.lower().endswith("toebase")]
        blick = np.mean([b[n][0][seite] - b[eltern[n]][0][seite] for b in d["bilder"] for n in fuss]) if fuss else 1.0
    else:
        fuss = [n for n in b0 if "foot" in n.lower() or "toe" in n.lower()]
        blick = np.mean([b[n][1][seite] - b[n][0][seite] for b in d["bilder"] for n in fuss]) if fuss else 1.0
    if blick < 0:
        spiegeln = not spiegeln
    S = 400
    bild_nr = [0]
    def p(v):
        x = (v[seite] - mitte[bild_nr[0]] - (lo[0] + hi[0]) / 2) / gr * S + S / 2
        if spiegeln:
            x = S - x
        return (x, S - ((v[hoch] - lo[1]) / gr * S + 0.04 * S))
    nah = "left" if np.array(b0[ls][0])[tiefe] < np.array(b0[rs][0])[tiefe] else "right"
    bilder = []
    for i, b in enumerate(d["bilder"]):
        bild_nr[0] = i
        im = Image.new("RGB", (S, S), "white"); dr = ImageDraw.Draw(im)
        reihen = sorted(b.items(), key=lambda kv: seite_von(kv[0]) == nah)
        for n, (h, t) in reihen:
            if np.linalg.norm(np.array(h)) < 1e-4 or 'root' in n.lower():
                continue
            if gelenke:
                if not eltern.get(n) or "end" in n.lower() or "front" in n.lower():
                    continue
                h, t = b[eltern[n]][0], h
            farbe = (60, 60, 60) if seite_von(n) == nah else (170, 170, 170)
            if not seite_von(n):
                farbe = (100, 100, 100)
            dr.line([p(h), p(t)], fill=farbe, width=14)
            if n.lower() == "head":
                c = p(t) if not gelenke else p(np.array(t) + (np.array(t) - np.array(h)) * 0.8); dr.ellipse([c[0] - 22, c[1] - 22, c[0] + 22, c[1] + 22], fill=(100, 100, 100))
        im.save(aus / f"b{i:03d}.png"); bilder.append(im.resize((160, 160)))
    o = Image.new("RGB", (160 * 10, 175 * ((len(bilder) + 9) // 10)), "white"); dr = ImageDraw.Draw(o)
    for i, im in enumerate(bilder):
        o.paste(im, ((i % 10) * 160, (i // 10) * 175)); dr.text(((i % 10) * 160 + 4, (i // 10) * 175 + 160), str(i), fill="black")
    o.save(aus / "uebersicht.png"); print(len(bilder), "Bilder, Achsen hoch/seite/tiefe", hoch, seite, tiefe, "nah", nah)
