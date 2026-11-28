# chunk: Shatta S1 (rigged v3, posed by code: arms down + small talk sway) then Zalata Z1 (talking_stand). 187 frames.
from shotlib import *
sc, L = setup(); N = 187; SS = (0, 112); ZZ = (112, 187)
sh_arm, sh_face, shall = load(G + 'shatta_rigged_v3.glb')
rig = bpy.data.objects.new('shrig', None); sc.collection.objects.link(rig); sh_arm.parent = rig; rig.location = (0.2, -0.6, 0)
pb = sh_arm.pose.bones
for side, sgn in (('L', 1), ('R', -1)):
    pb['upperarm.' + side].rotation_mode = 'XYZ'; pb['forearm.' + side].rotation_mode = 'XYZ'
for f in range(0, N, 6):                                   # arms down, nervous small gestures while he talks («ثقوا فيا»)
    w = math.sin(f / 7.0) * 0.12
    for side, sgn in (('L', 1), ('R', -1)):
        b = pb['upperarm.' + side]; b.rotation_euler = (1.2 + w, 0, 0); b.keyframe_insert('rotation_euler', frame=f)
        c = pb['forearm.' + side]; c.rotation_euler = (0.25 + w * 0.5, 0, 0); c.keyframe_insert('rotation_euler', frame=f)
    pb['head'].rotation_mode = 'XYZ'; pb['head'].rotation_euler = (0, 0, math.sin(f / 9.0) * 0.08); pb['head'].keyframe_insert('rotation_euler', frame=f)
lipsync(sh_face, A + 'S1.mp3', 0.3, N, {'mouth_smile_wide': 0.4})
zl, zlf, zlall = load(G + 'zalata_mixamo_v3face_talking_stand.glb'); zrig = bpy.data.objects.new('zrig', None); sc.collection.objects.link(zrig); zl.parent = zrig; zrig.location = (-0.6, -0.6, 0)
lipsync(zlf, A + 'Z1.mp3', 4.85, N)
vis(shall + [rig], SS, N); vis(zlall, ZZ, N)
light('AREA', (-1.5, -4.5, 3.8), 170, (0.5, 0.62, 1.0), 4); light('AREA', (1.8, -2.0, 2.4), 90, (1.0, 0.7, 0.38), 1.2); light('AREA', (0, 2.0, 4.2), 120, (0.45, 0.55, 1.0), 3)
cam = camera()
camkey(cam, 0, (1.2, -5.8, 1.7), (0.2, -0.6, 1.45)); camkey(cam, 111, (0.8, -4.8, 1.7), (0.2, -0.6, 1.55))
camkey(cam, 112, (-1.8, -5.8, 1.8), (-0.6, -0.6, 1.55)); camkey(cam, 186, (-1.4, -5.0, 1.8), (-0.6, -0.6, 1.65))
finish('/home/claude/stickman/kaddab/15/3d/fr6', N)
