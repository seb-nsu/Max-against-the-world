"""Blender (bpy): ein glTF-Gang von der Seite rendern, als Lage-Vorlage für den gemalten Seitengang.

Stufe C Runde 7 (13.12.2026): Max' und Opas Seitengang waren Teile-Rigs bzw. Stempel und lasen sich als „mehrere
Beine“, Opas Hand hing ohne Arm. Die vorhandenen 3D-Modelle (keine Credits) liefern je Bild die Lage der Beine.
Kamera von der Seite (Bildrechts = Gehrichtung), je Bild zwei Pässe:
  b_NNN.png  flach eingefärbt mit Textur
  s_NNN.png  Seiten-Maske aus den Gewichten: rot linkes Bein (fern), grün rechtes Bein (nah), gelb rechter
             Unterarm + Hand, magenta linker Unterarm + Hand, blau Rest
seite.json: je Bild Hüfthöhe und Fußneigung aus den Knochen (`neigung`, dz/dy Ferse→Zehe).

Aufruf (`pip install bpy`, ohne Bildschirm mit xvfb-run):
  AKTION=0 FUSS_DREHEN=40 xvfb-run -a python3 tools/lauf_rig/seite_rendern.py <glb> <ziel> [bilder=16]
  BIS=<Bilder je Zyklus> begrenzt den Bereich auf einen Zyklus (Opa: BIS=33.333, 24 Bilder).
Daraus werden die Klassenbilder in tools/nacharbeit/quellen/stufe_c/render_<figur>_gang/ (Max: Skalierung 0,302;
Opa: 0,41 × 0,395); gemalt wird in tools/nacharbeit/render_gang.py und stufe_c.py (_max_gang_aus_render,
_opa_gang_aus_render).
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
# Meshy setzt die Fußspitzen 35 bis 50 Grad nach außen; von der Seite wirken die Schuhe dann verkürzt.
# FUSS_DREHEN dreht die Unterschenkel um ihre Längsachse zurück (Max: 40).
FUSS_DREHEN = float(os.environ.get("FUSS_DREHEN", "0"))


def szene(seiten):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=GLB)
    for o in bpy.data.objects:
        if o.name.startswith("Icosphere"):
            o.hide_render = True
    arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
    act = bpy.data.actions[int(os.environ.get("AKTION", "0"))]
    print("AKTIONEN", [a.name for a in bpy.data.actions])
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
    # von der Seite: Kamera bei +X, Blick nach −X (Bildrechts = Gehrichtung −Y)
    cam.rotation_euler = (math.radians(90), 0, math.radians(-90))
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
        def arm_w(v, seite):
            return sum(g.weight for g in v.groups
                       if gi[g.group].startswith(seite) and any(t in gi[g.group] for t in ("ForeArm", "Hand")))
        att = me.data.color_attributes.new("seite", "FLOAT_COLOR", "POINT")
        for v in me.data.vertices:
            att.data[v.index].color = ((1, 0, 0, 1) if bein(v, "Left") > 0.5 else
                                       (0, 1, 0, 1) if bein(v, "Right") > 0.5 else
                                       (1, 1, 0, 1) if arm_w(v, "Right") > 0.5 else
                                       (1, 0, 1, 1) if arm_w(v, "Left") > 0.5 else (0, 0, 1, 1))
        me.data.color_attributes.active_color = att
        sh.color_type = "VERTEX"
    return sc, cam, arm, act


daten = []
for pass_name, seiten in (("b", False), ("s", True)):
    sc, cam, arm, act = szene(seiten)
    huefte = next(pb for pb in arm.pose.bones if "hip" in pb.name.lower())
    f0, f1 = act.frame_range
    if os.environ.get("BIS"):
        f1 = f0 + float(os.environ["BIS"])
    for n in range(ANZAHL):
        f = f0 + (f1 - f0) * n / ANZAHL
        sc.frame_set(int(f), subframe=f - int(f))
        hp = arm.matrix_world @ huefte.head
        cam.location = (hp.x - 10, hp.y, KAMERA_Z)   # folgt der Hüfte: Gehen auf der Stelle
        if not seiten:
            lf = arm.matrix_world @ arm.pose.bones["LeftFoot"].head
            rf = arm.matrix_world @ arm.pose.bones["RightFoot"].head
            fuss = []
            for seite in ("Left", "Right"):
                a = arm.matrix_world @ arm.pose.bones[seite + "Foot"].head
                b = arm.matrix_world @ arm.pose.bones[seite + "ToeBase"].tail
                fuss.append(round(math.degrees(math.atan2(b.x - a.x, a.y - b.y)), 1))
            print("FUSS", n, fuss)
            neig={}
            for seite in ("Left", "Right"):
                a_ = arm.matrix_world @ arm.pose.bones[seite + "Foot"].head
                b_ = arm.matrix_world @ arm.pose.bones[seite + "ToeBase"].tail
                neig[seite] = round((b_.z - a_.z) / (b_.y - a_.y), 3) if abs(b_.y - a_.y) > 1e-4 else 0
            daten.append(dict(neigung=neig, fuss_grad=fuss, huefte_z=round(hp.z, 4), links_y=round(lf.y - hp.y, 4), rechts_y=round(rf.y - hp.y, 4)))
        sc.render.filepath = os.path.join(ZIEL, "%s_%03d.png" % (pass_name, n))
        bpy.ops.render.render(write_still=True)
with open(os.path.join(ZIEL, "seite.json"), "w", encoding="utf-8") as f:
    json.dump(dict(glb=os.path.basename(GLB), ortho=ORTHO, breite=BREITE, hoehe=HOEHE, kamera_z=KAMERA_Z,
                   bilder=daten), f, indent=1)
print("FERTIG", ANZAHL, "Bilder nach", ZIEL)
