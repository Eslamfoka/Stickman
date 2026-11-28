# chunk: hook (Aziza climbs the stairs at night with the lit fanous, back to camera) + Tota T1. 241 frames.
from shotlib import *
sc, L = setup(); N = 241; HK = (0, 117); TT = (117, 241)
az, azf, azall = load(H + 'robe-handpop/aziza/aziza_mixamo_v3face_walking_FIX-CAND.glb'); loop_action(az)
rig = bpy.data.objects.new('azrig', None); sc.collection.objects.link(rig); az.parent = rig; rig.rotation_euler = (0, 0, math.radians(180))
for f, y in ((0, -1.5), (116, 1.3)):
    z = max(0.0, (y + 1.2) * 1.125 + 0.18); rig.location = (2.5, y, z); rig.keyframe_insert('location', frame=f)
# lit fanous in her hand: small emissive box + warm point light following her
fm = bpy.data.materials.new('fan'); fm.use_nodes = True; b = fm.node_tree.nodes['Principled BSDF']
b.inputs['Emission Color'].default_value = (1, 0.7, 0.3, 1); b.inputs['Emission Strength'].default_value = 25
bpy.ops.mesh.primitive_cube_add(size=0.18); fan = bpy.context.object; fan.data.materials.append(fm)
bpy.ops.mesh.primitive_cone_add(radius1=0.14, depth=0.16); cone = bpy.context.object; cone.parent = fan; cone.location = (0, 0, 0.17)
pl = light('POINT', (0, 0, 0), 220, (1.0, 0.66, 0.3)); pl.data.shadow_soft_size = 0.05; pl.parent = fan
fan.parent = rig; fan.location = (0.5, -0.1, 1.0)            # beside her right hand (armature space, she faces +y)
tt, ttf, ttall = load(G + 'tota_mixamo_v3face_talking_stand.glb'); tt.location = (0.0, -0.8, 0); tt.rotation_euler = (0, 0, math.radians(-6))
lipsync(ttf, A + 'T1.mp3', 5.0, N, {'brows_surprised': 0.4})
vis(azall + [fan, cone], HK, N); vis(ttall, TT, N)
pl.data.energy = 220; pl.data.keyframe_insert('energy', frame=0); pl.data.keyframe_insert('energy', frame=116); pl.data.energy = 0; pl.data.keyframe_insert('energy', frame=117)
# night lighting: very dark during the hook, normal night for Tota
key = light('AREA', (-1.5, -4.5, 3.8), 170, (0.5, 0.62, 1.0), 4); fill = light('AREA', (1.8, -2.0, 2.4), 90, (1.0, 0.7, 0.38), 1.2); back = light('AREA', (0, 2.0, 4.2), 120, (0.45, 0.55, 1.0), 3)
lan = bpy.data.objects['lantern']
for o, hv in ((key, 25), (fill, 0), (back, 30), (lan, 0)):
    nv = o.data.energy; o.data.energy = hv; o.data.keyframe_insert('energy', frame=0); o.data.keyframe_insert('energy', frame=116)
    o.data.energy = nv; o.data.keyframe_insert('energy', frame=117)
cam = camera()
camkey(cam, 0, (-1.8, -6.8, 2.2), (2.6, 0.0, 2.3)); camkey(cam, 116, (-1.4, -5.8, 2.8), (2.6, 1.2, 3.6))
camkey(cam, 117, (0.8, -5.2, 1.35), (0.0, -0.8, 1.05)); camkey(cam, 240, (0.45, -4.3, 1.3), (0.0, -0.8, 1.15))
finish('/home/claude/stickman/kaddab/15/3d/fr5', N)
