# عمارة نعناعة — مدخل العمارة 3D (toon style, built once, reused). Layout follows the canonical lobby (s1e10/bg/morning.png):
# tiled floor, cream walls + dark green dado, wooden bench + mailboxes on the left, iron-glass street door at the back,
# staircase with iron railing on the right, the doorman's room door under the stairs, hanging lantern.
import bpy, math
def mat(name, col, rough=0.8, emit=None, strength=0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = strength
    return m
def box(name, loc, size, m, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot); o = bpy.context.object; o.name = name; o.scale = size
    o.data.materials.append(m); return o
def tiles():
    m = bpy.data.materials.new('tiles'); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    ch = nt.nodes.new('ShaderNodeTexChecker'); ch.inputs['Scale'].default_value = 36
    ch.inputs['Color1'].default_value = (0.36, 0.33, 0.28, 1); ch.inputs['Color2'].default_value = (0.13, 0.15, 0.18, 1)
    nt.links.new(ch.outputs['Color'], b.inputs['Base Color']); b.inputs['Roughness'].default_value = 0.35
    return m
def build():
    WALL = mat('wall', (0.45, 0.34, 0.2)); DADO = mat('dado', (0.13, 0.19, 0.16), 0.5); WOOD = mat('wood', (0.16, 0.08, 0.035), 0.6)
    IRON = mat('iron', (0.02, 0.02, 0.025), 0.4); GLASS = mat('glass', (0.05, 0.08, 0.16), 0.2, (0.10, 0.16, 0.34), 0.5)
    BRASS = mat('brass', (0.55, 0.38, 0.12), 0.35); STEP = mat('step', (0.34, 0.32, 0.29), 0.4); LAMP = mat('lamp', (1, 0.8, 0.5), 0.5, (1, 0.7, 0.35), 18)
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0.5, 0)); f = bpy.context.object; f.name = 'floor'; f.scale = (9, 12, 1); f.data.materials.append(tiles())
    # walls: back (y=+3.2), left (x=-3.4), right beyond stairs (x=+3.6); dado band 0..1.1 m
    box('wall_back', (0, 3.3, 2.5), (9, 0.2, 5), WALL); box('dado_back', (0, 3.18, 0.55), (9, 0.06, 1.1), DADO)
    box('wall_left', (-3.5, 0, 2.5), (0.2, 9, 5), WALL); box('dado_left', (-3.38, 0, 0.55), (0.06, 9, 1.1), DADO)
    box('wall_right', (3.7, 0, 2.5), (0.2, 9, 5), WALL); box('ceiling', (0, 0, 5), (9, 9, 0.2), WALL)
    # street door (back centre): dark frame + glass + iron bars + arch transom
    box('door_frame', (0.2, 3.15, 1.5), (1.7, 0.12, 3.0), WOOD); box('door_glass', (0.2, 3.1, 1.55), (1.45, 0.05, 2.75), GLASS)
    for i in range(7): box(f'bar{i}', (0.2 - 0.6 + i * 0.2, 3.06, 1.55), (0.025, 0.03, 2.7), IRON)
    for z in (0.9, 1.9): box(f'hbar{z}', (0.2, 3.06, z), (1.45, 0.03, 0.03), IRON)
    # mailboxes (left of the door on the back wall)
    for r in range(3):
        for c in range(5):
            box(f'mb{r}{c}', (-2.6 + c * 0.42, 3.12, 1.7 + r * 0.36), (0.38, 0.14, 0.32), WOOD); box(f'mbs{r}{c}', (-2.6 + c * 0.42, 3.04, 1.74 + r * 0.36), (0.18, 0.02, 0.05), BRASS)
    # staircase on the right: 12 steps rising toward the back + iron railing
    for i in range(12):
        box(f'step{i}', (2.55, -1.2 + i * 0.32, 0.09 + i * 0.18), (1.6, 0.34, 0.18 + i * 0.36), STEP)
    import mathutils
    a = mathutils.Vector((1.72, -1.2, 1.0)); b_ = mathutils.Vector((1.72, 2.6, 3.1)); d = b_ - a
    bpy.ops.mesh.primitive_cylinder_add(radius=0.04, depth=d.length, location=(a + b_) / 2); rail = bpy.context.object; rail.data.materials.append(WOOD)
    rail.rotation_euler = d.to_track_quat('Z', 'Y').to_euler()
    for i in range(0, 12):
        p = a + d * (i / 11.0); box(f'bal{i}', (p.x, p.y, (p.z - 0.05 + 0.09 + i * 0.18) / 2 + 0.02), (0.03, 0.03, p.z - 0.09 - i * 0.18), IRON)
    box('newel', (1.72, -1.25, 0.6), (0.14, 0.14, 1.2), WOOD)
    # doorman's room door under the stairs (right wall side)
    box('room_door', (3.58, 1.6, 1.0), (0.08, 0.95, 2.0), WOOD); box('room_knob', (3.52, 1.25, 1.0), (0.04, 0.06, 0.06), BRASS)
    # wooden bench (left, facing the camera)
    box('bench_seat', (-1.6, 0.4, 0.46), (1.9, 0.5, 0.07), WOOD); box('bench_back', (-1.6, 0.66, 0.9), (1.9, 0.06, 0.85), WOOD)
    for x in (-2.45, -0.75):
        for y in (0.2, 0.62): box(f'leg{x}{y}', (x, y, 0.22), (0.07, 0.07, 0.44), WOOD)
    box('arm_l', (-2.5, 0.4, 0.66), (0.08, 0.5, 0.06), WOOD); box('arm_r', (-0.7, 0.4, 0.66), (0.08, 0.5, 0.06), WOOD)
    # hanging lantern + its light
    box('lamp_chain', (0.2, 1.0, 4.6), (0.02, 0.02, 0.8), IRON); box('lamp', (0.2, 1.0, 4.0), (0.22, 0.22, 0.34), LAMP)
    ld = bpy.data.lights.new('lantern', 'POINT'); ld.energy = 260; ld.color = (1.0, 0.68, 0.36); ld.shadow_soft_size = 0.3
    lo = bpy.data.objects.new('lantern', ld); bpy.context.scene.collection.objects.link(lo); lo.location = (0.2, 1.0, 3.75)
    return dict(bench_seat_z=0.495, bench_x=-1.6, bench_y=0.4)
