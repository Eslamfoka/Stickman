# shared helpers for the Fanoos 3D chunks (lobby3d + char3d GLBs + lip-sync + camera keys)
import bpy, math, mathutils, numpy as np, subprocess, os, sys
sys.path.insert(0, '/home/claude/stickman/kaddab/15/3d'); import lobby3d
H = '/tmp/hub2/handoff/qc-claude-char3d-fixes-2026-11-28/'; G = '/home/claude/stickman/kaddab/15/3d/glb/'; A = '/home/claude/stickman/kaddab/15/audio/'
FPS = 24
def env(path):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-f', 'f32le', '-ac', '1', '-ar', '24000', '-'], capture_output=True).stdout, np.float32)
    n = len(a) // 1000; e = np.array([np.sqrt(np.mean(a[i * 1000:(i + 1) * 1000] ** 2)) for i in range(n)])
    return np.clip(e / max(1e-6, np.percentile(e, 95)), 0, 1)
def setup():
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = FPS
    L = lobby3d.build()
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs[1].default_value = 0.04
    sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'
    return sc, L
def load(path):
    before = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=path); new = [o for o in bpy.data.objects if o not in before]
    for o in new:
        if o.name.startswith('Icosphere'): o.hide_render = True; o.hide_viewport = True
    arm = [o for o in new if o.type == 'ARMATURE'][0]
    face = ([o for o in new if o.type == 'MESH' and o.data.shape_keys and 'mouth_open' in o.data.shape_keys.key_blocks] or [None])[0]
    return arm, face, [o for o in new if not o.name.startswith('Icosphere')]
def loop_action(arm, repeat=20):
    ad = arm.animation_data
    if not ad or not ad.action: return
    act = ad.action; ad.action = None; tr = ad.nla_tracks.new(); st = tr.strips.new('loop', 0, act); st.repeat = repeat
def lipsync(face, path, start, nframes, extra=None):
    if face is None: return
    e = env(path); kb = face.data.shape_keys.key_blocks
    for f in range(nframes):
        i = int((f / FPS - start) * 24); v = float(e[i]) if 0 <= i < len(e) else 0.0
        kb['mouth_open'].value = min(1, v * 0.9); kb['mouth_open'].keyframe_insert('value', frame=f)
        if 'blink' in kb: kb['blink'].value = 1.0 if (f % 70) in (0, 1, 2) else 0.0; kb['blink'].keyframe_insert('value', frame=f)
    for k, v in (extra or {}).items():
        if k in kb: kb[k].value = v; kb[k].keyframe_insert('value', frame=0)
def vis(objs, rng, nframes):
    for o in objs:
        for f in range(nframes):
            o.hide_render = not (rng[0] <= f < rng[1]); o.keyframe_insert('hide_render', frame=f)
def camera():
    sc = bpy.context.scene; d = bpy.data.cameras.new('cam'); cam = bpy.data.objects.new('cam', d); sc.collection.objects.link(cam); sc.camera = cam; d.lens = 50; return cam
def camkey(cam, f, loc, tgt):
    cam.location = loc; dv = mathutils.Vector(tgt) - mathutils.Vector(loc); cam.rotation_euler = dv.to_track_quat('-Z', 'Y').to_euler()
    cam.keyframe_insert('location', frame=f); cam.keyframe_insert('rotation_euler', frame=f)
def light(kind, loc, energy, color, size=1.0, tgt=(0, 0, 1.4)):
    d = bpy.data.lights.new(kind + str(loc), kind); d.energy = energy; d.color = color
    if kind == 'AREA': d.size = size
    o = bpy.data.objects.new(d.name, d); bpy.context.scene.collection.objects.link(o); o.location = loc
    o.rotation_euler = (mathutils.Vector(tgt) - mathutils.Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def finish(outdir, nframes):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = int(os.environ.get('SAMP', '6')); sc.cycles.use_denoising = True; sc.cycles.device = 'CPU'
    sc.render.resolution_x = int(os.environ.get('W', '960')); sc.render.resolution_y = int(os.environ.get('H', '540'))
    sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGB'; sc.render.use_persistent_data = True
    sc.frame_start = int(os.environ.get('F0', '0')); sc.frame_end = int(os.environ.get('F1', str(nframes - 1))); sc.render.filepath = outdir + '/f_'
    if os.environ.get('SAVE'):
        bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.environ['SAVE'], compress=True)
    else: bpy.ops.render.render(animation=True)
