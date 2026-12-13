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
# Meshy setzt die Fußspitzen 35 bis 50 Grad nach außen; von hinten wirken die Schuhe dann wie seitlich gesehen.
# Gemalt sind sie von hinten kurz (Ferse). Die Unterschenkel werden darum um ihre Längsachse nach innen gedreht
# (am Oberschenkel gedreht kippt das Knie zur Seite und der Unterschenkel schlägt seitlich aus).
FUSS_DREHEN = float(os.environ.get("FUSS_DREHEN", "38"))
# ANSICHT=vorn: von vorn (Max geht auf den Betrachter zu, gehen_vorn; Prüffund Nr 799, 12.12.2026)
VORN = os.environ.get("ANSICHT", "hinten") == "vorn"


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
    if FUSS_DREHEN:   # additive Spur über dem Gang (wie BUECKEN in quelle/3d/skripte/rendern.py)
        from mathutils import Quaternion
        arm.animation_data.action = None
        t1 = arm.animation_data.nla_tracks.new()
        t1.strips.new("gang", int(act.frame_range[0]), act)
        zus = bpy.data.actions.new("fuesse_innen")
        arm.animation_data.action = zus
        for seite, vz in (("Left", 1), ("Right", -1)):
            pb = arm.pose.bones[seite + "Leg"]
            pb.rotation_mode = "QUATERNION"
            pb.rotation_quaternion = Quaternion((0, 1, 0), math.radians(vz * FUSS_DREHEN))
            pb.keyframe_insert("rotation_quaternion", frame=1)
        arm.animation_data.action = None
        t2 = arm.animation_data.nla_tracks.new()
        st = t2.strips.new("fuesse_innen", 1, zus)
        st.blend_type = "COMBINE"
        st.extrapolation = "HOLD"
        st.frame_end = max(st.frame_end, act.frame_range[1] + 1)
    sc = bpy.context.scene
    cam = bpy.data.objects.new("Kamera", bpy.data.cameras.new("Kamera"))
    sc.collection.objects.link(cam)
    cam.data.type = "ORTHO"
    cam.data.ortho_scale = ORTHO
    cam.data.clip_end = 100
    # von hinten: Kamera bei +Y, Blick nach −Y; von vorn: Kamera bei −Y, Blick nach +Y
    cam.rotation_euler = (math.radians(90), 0, 0 if VORN else math.radians(180))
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
        cam.location = (hp.x, hp.y + (-10 if VORN else 10), KAMERA_Z)   # folgt der Hüfte: Gehen auf der Stelle
        if not seiten:
            lf = arm.matrix_world @ arm.pose.bones["LeftFoot"].head
            rf = arm.matrix_world @ arm.pose.bones["RightFoot"].head
            fuss = []
            for seite in ("Left", "Right"):
                a = arm.matrix_world @ arm.pose.bones[seite + "Foot"].head
                b = arm.matrix_world @ arm.pose.bones[seite + "ToeBase"].tail
                fuss.append(round(math.degrees(math.atan2(b.x - a.x, a.y - b.y)), 1))
            print("FUSS", n, fuss)
            daten.append(dict(fuss_grad=fuss, huefte_z=round(hp.z, 4), links_y=round(lf.y - hp.y, 4), rechts_y=round(rf.y - hp.y, 4)))
        sc.render.filepath = os.path.join(ZIEL, "%s_%03d.png" % (pass_name, n))
        bpy.ops.render.render(write_still=True)
with open(os.path.join(ZIEL, "hinten.json"), "w", encoding="utf-8") as f:
    json.dump(dict(glb=os.path.basename(GLB), ortho=ORTHO, breite=BREITE, hoehe=HOEHE, kamera_z=KAMERA_Z,
                   bilder=daten), f, indent=1)
print("FERTIG", ANZAHL, "Bilder nach", ZIEL)
