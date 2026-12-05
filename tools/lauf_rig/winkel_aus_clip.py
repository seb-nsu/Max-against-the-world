"""Blender: Beinwinkel einer Bewegung in der Seitenansicht auslesen (für das gemalte 2D-Rig).
Winkel jedes Beinteils gegen die Senkrechte, positiv = nach vorn (Blickrichtung -Y).
Kopie von E:/Claude/Spiele-Basis/assets/max/quelle/3d/skripte/winkel_arme.py (AP-00, 2.12.2026). Liest auch Armwinkel, Rumpfneigung
und Hüfthöhe ("hoehe", für "bob": "huefte" in bein_rig.py). Braucht Blender (läuft auf Sebastians PC, Blender 4.x).
Aufruf: blender -b --python tools/lauf_rig/winkel_aus_clip.py -- figur.glb aktion schritt tools/lauf_rig/clips/<name>.json
Die Aktion heißt im Meshy-GLB meist wie der Clip (Liste: bpy.data.actions); schritt 1 = jedes Bild."""
import bpy, sys, json, math
argv = sys.argv[sys.argv.index("--") + 1:]
glb, aktion, schritt, ziel = argv[0], argv[1], int(argv[2]), argv[3]
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=glb)
arm = next(o for o in bpy.data.objects if o.type == "ARMATURE")
act = bpy.data.actions[aktion]
for tr in list(arm.animation_data.nla_tracks):
    arm.animation_data.nla_tracks.remove(tr)
arm.animation_data.action = act
if hasattr(arm.animation_data, "action_slot") and len(getattr(act, "slots", [])):
    arm.animation_data.action_slot = act.slots[0]
sc = bpy.context.scene
f0, f1 = int(act.frame_range[0]), int(act.frame_range[1])
pb = arm.pose.bones


def w(name):
    return arm.matrix_world @ pb[name].head


def winkel(a, b):
    """Winkel der Strecke a->b gegen 'senkrecht nach unten', vorwärts (-Y) positiv"""
    vor = -(b.y - a.y)
    ab = -(b.z - a.z)
    return math.atan2(vor, ab)


bilder = []
for f in range(f0, f1 + 1, schritt):
    sc.frame_set(f)
    eintrag = {}
    for seite, k in (("Right", "nah"), ("Left", "fern")):
        h, kn, fu, ze = w(seite + "UpLeg"), w(seite + "Leg"), w(seite + "Foot"), w(seite + "ToeBase")
        eintrag[k] = [winkel(h, kn), winkel(kn, fu), winkel(fu, ze) - math.pi / 2]
        try:
            s_, e_, h_ = w(seite + "Arm"), w(seite + "ForeArm"), w(seite + "Hand")
            eintrag[k + "_arm"] = [winkel(s_, e_), winkel(e_, h_)]
        except KeyError:
            pass
    hip, kopf = w("Hips"), w("Head")
    eintrag["rumpf"] = winkel(kopf, hip)   # Neigung des Oberkörpers
    eintrag["hoehe"] = hip.z
    bilder.append(eintrag)
json.dump(bilder, open(ziel, "w"), indent=1)
print("WINKEL", len(bilder))
