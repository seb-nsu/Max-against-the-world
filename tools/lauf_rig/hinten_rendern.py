"""Blender (bpy): Max' Meshy-Gang von hinten rendern, als Vorlage für den Rückengang (`gehen_hinten`).

Animationsprüfung 10. Dezember 2026: Der alte Rückengang hatte nur vier gemalte Posen, jede doppelt, und die
Kontaktposen standen breit wie ein V. Das 3D-Max mit dem Meshy-Gang (`quelle/3d/max/max_gehen.glb`, Aktion
`walking_man`) liegt schon vor, darum kostet der neue Gang keine Credits. Gerendert werden je Bild zwei Pässe:
  b_NNN.png  flach eingefärbt mit Textur (Jeans, Bündchen, Schuh, Sohle)
  s_NNN.png  Seiten-Maske aus den Gewichten: rot linkes Bein, grün rechtes Bein, blau Rest
Dazu hinten.json mit Hüfthöhe und Fußtiefe je Bild (welches Bein näher an der Kamera ist).

Aufruf (Blender 4.5+ oder `pip install bpy`; ohne Bildschirm mit xvfb-run):
  blender -b --python tools/lauf_rig/hinten_rendern.py -- <max_gehen.glb> <ziel> [bilder=16]
  xvfb-run -a python3 tools/lauf_rig/hinten_rendern.py <max_gehen.glb> <ziel> [bilder=16]
Danach: python3 tools/nacharbeit/max_rueckengang.py --aus-render <ziel>
"""
import json
import math
import os
import sys

import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
GLB, ZIEL = argv[0], argv[1]
ANZAHL = int(argv[2]) if len(argv) > 2 else 16
os.makedirs(ZIEL, exist_ok=True)

ORTHO, BREITE, HOEHE, KAMERA_Z = 2.2, 480, 600, 0.95   # 272,7 px je Meter, Boden in Zeile 559


def szene(seiten):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=GLB)
    for o in bpy.data.objects:
        if o.name.startswith("Icosphere"):
            o.hide_render = True
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    act = bpy.data.actions[0]
    for tr in list(arm.animation_data.nla_tracks):
        arm.animation_data.nla_tracks.remove(tr)
    arm.animation_data.action = act
    if hasattr(arm.animation_data, "action_slot") and len(getattr(act, "slots", [])):
        arm.animation_data.action_slot = act.slots[0]
    sc = bpy.context.scene
    cam = bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera"))
    sc.collection.objects.link(cam)
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = ORTHO
    cam.data.clip_end = 100
    cam.rotation_euler = (math.radians(90), 0, math.radians(180))   # von hinten: Kamera bei +Y, Blick nach −Y
    sc.camera = cam
    sc.render.resolution_x, sc.render.resolution_y = BREITE, HOEHE
    sc.render.film_transparent = True
    sc.render.engine = "BLENDER_WORKBENCH"
    sh = sc.display.shading
    sh.light = "FLAT"
    sh.color_type = "TEXTURE"
    sh.show_object_outline = False
    sh.show_cavity = False
    if seiten:
        me = next(o for o in bpy.data.objects if o.type == "MESH" and not o.name.startswith("Icosphere"))
        gi = {g.index: g.name for g in me.vertex_groups}

        def bein(v, seite):
            return sum(g.weight for g in v.groups
                       if gi[g.group].startswith(seite) and any(t in gi[g.group] for t in ("Leg", "Foot", "Toe")))
        att = me.data.color_attributes.new("seite", "FLOAT_COLOR", "POINT")
        for v in me.data.vertices:
            att.data[v.index].color = ((1, 0, 0, 1) if bein(v, "Left") > 0.5 else
                                       (0, 1, 0, 1) if bein(v, "Right") > 0.5 else (0, 0, 1, 1))
        me.data.color_attributes.active_color = att
        sh.color_type = "VERTEX"
    return sc, cam, arm, act


daten = []
for pass_name, seiten in (("b", False), ("s", True)):
    sc, cam, arm, act = szene(seiten)
    huefte = next(pb for pb in arm.pose.bones if "hip" in pb.name.lower())
    f0, f1 = act.frame_range
    for n in range(ANZAHL):
        f = f0 + (f1 - f0) * n / ANZAHL
        sc.frame_set(int(f), subframe=f - int(f))
        hp = arm.matrix_world @ huefte.head
        cam.location = (hp.x, hp.y + 10, KAMERA_Z)   # folgt der Hüfte: Gehen auf der Stelle
        if not seiten:
            lf = arm.matrix_world @ arm.pose.bones["LeftFoot"].head
            rf = arm.matrix_world @ arm.pose.bones["RightFoot"].head
            daten.append(dict(huefte_z=round(hp.z, 4), links_y=round(lf.y - hp.y, 4), rechts_y=round(rf.y - hp.y, 4)))
        sc.render.filepath = os.path.join(ZIEL, "%s_%03d.png" % (pass_name, n))
        bpy.ops.render.render(write_still=True)
with open(os.path.join(ZIEL, "hinten.json"), "w", encoding="utf-8") as f:
    json.dump(dict(glb=os.path.basename(GLB), ortho=ORTHO, breite=BREITE, hoehe=HOEHE, kamera_z=KAMERA_Z,
                   bilder=daten), f, indent=1)
print("FERTIG", ANZAHL, "Bilder nach", ZIEL)
