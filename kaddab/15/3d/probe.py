import bpy, sys, mathutils
H='/tmp/hub2/handoff/qc-claude-char3d-fixes-2026-11-28/'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=H+'robe-handpop/aziza/aziza_mixamo_v3face_talking_stand_FIX2-CAND.glb')
sc=bpy.context.scene
for o in bpy.data.objects:
    if o.type=='MESH':
        bb=[o.matrix_world @ mathutils.Vector(c) for c in o.bound_box]
        print(o.name, 'min', [round(min(v[i] for v in bb),2) for i in range(3)], 'max', [round(max(v[i] for v in bb),2) for i in range(3)], o.hide_render, o.parent.name if o.parent else None)
a=bpy.data.actions[0]; print('frames', a.frame_range[:], sc.render.fps)
