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
B_arm,B_face,B_all=load(H+'24-sit/bondoq_mixamo_v3face_sit_talking_CUFFFIX_FLOOR-CAND.glb','bondo')
Z_arm,Z_face,Z_all=load(H+'robe-handpop/aziza/aziza_mixamo_v3face_talking_stand_FIX2-CAND.glb','aziza')
# shot timing (frames)
S1=(0,86); S2=(86,240)
B_START=0.3; A_START=3.8
def lipsync(face, path, start, kind):
    e=env(path); kb=face.data.shape_keys.key_blocks
    for f in range(0,241):
        i=int((f/FPS-start)*24); v=float(e[i]) if 0<=i<len(e) else 0.0
        kb['mouth_open'].value=min(1,v*0.9); kb['mouth_open'].keyframe_insert('value',frame=f)
        kb['mouth_O'].value=0.25*v if (f//3)%3==0 else 0.0; kb['mouth_O'].keyframe_insert('value',frame=f)
        bl=1.0 if (f%70) in (0,1,2) else 0.0; kb['blink'].value=bl; kb['blink'].keyframe_insert('value',frame=f)
    for k,v in kind.items(): kb[k].value=v; kb[k].keyframe_insert('value',frame=0)
lipsync(B_face, A+'B1.mp3', B_START, {'brows_surprised':1.0,'eyes_wide':0.8})
lipsync(Z_face, A+'A1.mp3', A_START, {'brows_angry':0.9,'mouth_frown':0.6})
# bench under Bandaq
bpy.ops.mesh.primitive_cube_add(size=1, location=(0,0.15,0.0)); bench=bpy.context.object; bench.name='bench'
mat=bpy.data.materials.new('wood'); mat.use_nodes=True; mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(0.06,0.03,0.015,1)
bench.data.materials.append(mat)
# find seat height: hips z of sit clip at frame 10
sc.frame_set(10); hz=(B_arm.matrix_world @ B_arm.pose.bones['mixamorig:Hips'].head).z if 'mixamorig:Hips' in B_arm.pose.bones else 0.9
bench.scale=(2.2,0.7,hz-0.12); bench.location=(0,0.1,(hz-0.12)/2)
# visibility per shot
def vis(objs, on_ranges):
    for o in objs+[]:
        for f in range(0,241):
            show=any(a<=f<b for a,b in on_ranges); o.hide_render=not show; o.keyframe_insert('hide_render',frame=f)
vis([o for o in B_all if not o.name.startswith('Icosphere')]+[bench],[S1]); vis([o for o in Z_all if not o.name.startswith('Icosphere')],[S2])
# camera
cam_d=bpy.data.cameras.new('cam'); cam=bpy.data.objects.new('cam',cam_d); sc.collection.objects.link(cam); sc.camera=cam; cam_d.lens=50
def camkey(f, loc, tgt):
    cam.location=loc; d=mathutils.Vector(tgt)-mathutils.Vector(loc); cam.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    cam.keyframe_insert('location',frame=f); cam.keyframe_insert('rotation_euler',frame=f)
camkey(0,(0.5,-7.6,1.5),(0,0,1.2)); camkey(85,(0.35,-6.4,1.5),(0,0,1.25))
camkey(86,(-0.6,-7.2,1.7),(0,0,1.45)); camkey(240,(-0.35,-5.4,1.8),(0,0,1.6))
for fc in cam.animation_data.action.fcurves if hasattr(cam.animation_data.action,'fcurves') else []:
    for k in fc.keyframe_points: k.interpolation='BEZIER'
# lights: cool moon key + warm fanous rim
def light(kind,loc,energy,color,size=1.0):
    d=bpy.data.lights.new(kind+str(loc),kind); d.energy=energy; d.color=color
    if kind=='AREA': d.size=size
    o=bpy.data.objects.new(d.name,d); sc.collection.objects.link(o); o.location=loc
    o.rotation_euler=(mathutils.Vector((0,0,1.4))-mathutils.Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
light('AREA',(-2.5,-3.5,3.5),900,(0.75,0.82,1.0),3); light('AREA',(2.2,-1.5,2.2),350,(1.0,0.72,0.4),1.2); light('AREA',(0,2.5,3),500,(0.6,0.7,1.0),2)
w=bpy.data.worlds.new('w'); sc.world=w; w.use_nodes=True; w.node_tree.nodes['Background'].inputs[1].default_value=0.25
sc.render.film_transparent=True
# shadow catcher floor
bpy.ops.mesh.primitive_plane_add(size=20,location=(0,0,0)); fl=bpy.context.object; fl.is_shadow_catcher=True
sc.render.engine='CYCLES' if ENGINE=='CYCLES' else 'BLENDER_EEVEE'
if ENGINE=='CYCLES':
    sc.cycles.samples=int(os.environ.get('SAMP','24')); sc.cycles.use_denoising=True; sc.cycles.device='CPU'
sc.render.resolution_x,sc.render.resolution_y=RES; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_mode='RGBA'; sc.render.use_persistent_data=True
sc.frame_start=int(os.environ.get('F0','0')); sc.frame_end=int(os.environ.get('F1','239'))
sc.render.filepath='/home/claude/stickman/kaddab/15/3d/fr/f_'
bpy.ops.render.render(animation=True)
