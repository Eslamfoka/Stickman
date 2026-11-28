# 10 s 3D test of kaddab 15 «فانوس البواب»: Bandaq (sit_talking, B1) then Aziza (talking_stand, A1). Owner request 28/11 17:46.
import bpy, sys, math, mathutils, numpy as np, subprocess, os
H='/tmp/hub2/handoff/qc-claude-char3d-fixes-2026-11-28/'
A='/home/claude/stickman/kaddab/15/audio/'
FPS=24; ENGINE=os.environ.get('ENG','CYCLES'); RES=(int(os.environ.get('W','1280')),int(os.environ.get('H','720')))
def env(path):
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',path,'-f','f32le','-ac','1','-ar','24000','-'],capture_output=True).stdout,np.float32)
    n=len(a)//1000; e=np.array([np.sqrt(np.mean(a[i*1000:(i+1)*1000]**2)) for i in range(n)])  # 24 per s
    e=e/ max(1e-6,np.percentile(e,95)); return np.clip(e,0,1)
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene; sc.render.fps=FPS
def load(path, name):
    before=set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); new=[o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.name.startswith('Icosphere'): o.hide_render=True; o.hide_viewport=True
    arm=[o for o in new if o.type=='ARMATURE'][0]; face=[o for o in new if o.type=='MESH' and 'Face_v3' in o.name][0]
    return arm, face, new
import sys as _s; _s.path.insert(0,'/home/claude/stickman/kaddab/15/3d'); import lobby3d; L=lobby3d.build()
B_arm,B_face,B_all=load(H+'robe-handpop/sawsan/sawsan_mixamo_v3face_talking_stand_FIX2-CAND.glb','sawsan')
Z_arm,Z_face,Z_all=load(H+'robe-handpop/nana/nana_mixamo_v3face_talking_stand_FIX2-CAND.glb','nana')
# shot timing (frames)
S1=(0,112); S2=(112,245)
B_START=0.3; A_START=4.9
def lipsync(face, path, start, kind):
    e=env(path); kb=face.data.shape_keys.key_blocks
    for f in range(0,246):
        i=int((f/FPS-start)*24); v=float(e[i]) if 0<=i<len(e) else 0.0
        kb['mouth_open'].value=min(1,v*0.9); kb['mouth_open'].keyframe_insert('value',frame=f)
        kb['mouth_O'].value=0.25*v if (f//3)%3==0 else 0.0; kb['mouth_O'].keyframe_insert('value',frame=f)
        bl=1.0 if (f%70) in (0,1,2) else 0.0; kb['blink'].value=bl; kb['blink'].keyframe_insert('value',frame=f)
    for k,v in kind.items(): kb[k].value=v; kb[k].keyframe_insert('value',frame=0)
lipsync(B_face, A+'W1.mp3', B_START, {'mouth_smile_wide':0.5})
lipsync(Z_face, A+'N1.mp3', A_START, {'mouth_smile_wide':0.6})
sc.frame_set(10)
hz=(B_arm.matrix_world @ B_arm.pose.bones['mixamorig:Hips'].head).z if 'mixamorig:Hips' in B_arm.pose.bones else 0.9
B_arm.location=(-0.4,-0.6,0); B_arm.rotation_euler=(0,0,math.radians(10))
Z_arm.location=(-1.0,-0.4,0); Z_arm.rotation_euler=(0,0,math.radians(8))
bench=None
# visibility per shot
def vis(objs, on_ranges):
    for o in objs+[]:
        for f in range(0,246):
            show=any(a<=f<b for a,b in on_ranges); o.hide_render=not show; o.keyframe_insert('hide_render',frame=f)
vis([o for o in B_all if not o.name.startswith('Icosphere')],[S1]); vis([o for o in Z_all if not o.name.startswith('Icosphere')],[S2])
# camera
cam_d=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cam_d); sc.collection.objects.link(cam); sc.camera=cam; cam_d.lens=50
def camkey(f, loc, tgt):
    cam.location=loc; d=mathutils.Vector(tgt)-mathutils.Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f)
camkey(0,(1.4,-6.4,1.9),(-0.4,-0.6,1.6)); camkey(111,(0.8,-5.0,1.85),(-0.4,-0.6,1.7))
camkey(112,(-2.4,-6.0,1.8),(-1.0,-0.4,1.5)); camkey(244,(-1.9,-4.7,1.8),(-1.0,-0.4,1.6))
for fc in cam.animation_data.action.fcurves if hasattr(cam.animation_data.action,'fcurves') else []:
    for k in fc.keyframe_points: k.interpolation='BEZIER'
# lights: cool moon key + warm fanous rim
def light(kind,loc,energy,color,size=1.0):
    d=bpy.data.lights.new(kind+str(loc),kind); d.energy=energy; d.color=color
    if kind=='AREA': d.size=size
    o=bpy.data.objects.new(d.name,d); sc.collection.objects.link(o); o.location=loc
    o.rotation_euler=(mathutils.Vector((0,0,1.4))-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
light('AREA',(-1.5,-4.5,3.8),170,(0.5,0.62,1.0),4); light('AREA',(1.8,-2.0,2.4),90,(1.0,0.7,0.38),1.2); light('AREA',(0,2.0,4.2),120,(0.45,0.55,1.0),3)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0.04; sc.view_settings.view_transform='Standard'; sc.view_settings.look='None'; sc.view_settings.exposure=0.0
sc.render.film_transparent=False
# shadow catcher floor

sc.render.engine='CYCLES' if ENGINE=='CYCLES' else 'BLENDER_EEVEE'
if ENGINE=='CYCLES':
    sc.cycles.samples=int(os.environ.get('SAMP','24')); sc.cycles.use_denoising=True; sc.cycles.device='CPU'
sc.render.resolution_x,sc.render.resolution_y=RES; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.use_persistent_data=True
sc.frame_start=int(os.environ.get('F0','0')); sc.frame_end=int(os.environ.get('F1','244'))
sc.render.filepath='/home/claude/stickman/kaddab/15/3d/fr4/f_'; sc.render.image_settings.color_mode='RGB'
if os.environ.get('SAVE'):
    sc.frame_start=0; sc.frame_end=244; sc.render.filepath='//frames/f_'
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.environ['SAVE'], compress=True)
else:
    bpy.ops.render.render(animation=True)
