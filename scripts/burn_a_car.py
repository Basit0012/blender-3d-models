"""Burns a car: chars the paint, takes out the glass, lights embers inside and sends smoke up from the cabin.

    blender -b street.blend -P burn_a_car.py -- --car "Car body" --out frames --frames 120

--car     the name of the car's body object
--glass   materials whose names start with this are taken out (default: Glass)
--out     the folder for the pictures
--frames  how many to make, at 12 a second of smoke time (default: 1)

The scene needs a camera. Nothing is saved over: the .blend file stays as it was.
"""
import argparse
import math
import os
import sys

import bpy
from mathutils import Vector

ask = argparse.ArgumentParser()
ask.add_argument('--car', required=True)
ask.add_argument('--glass', default='Glass')
ask.add_argument('--out', default='frames')
ask.add_argument('--frames', type=int, default=1)
ask = ask.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [])

scene = bpy.context.scene
car = bpy.data.objects.get(ask.car)
if not car:
    sys.exit(f'There is no object called "{ask.car}" in this file')
if not scene.camera:
    sys.exit('Add a camera first')


def material(name):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    m.node_tree.nodes.clear()
    return m, m.node_tree, m.node_tree.nodes.new('ShaderNodeOutputMaterial')


def ramp(tree, stops):
    node = tree.nodes.new('ShaderNodeValToRGB')
    marks = node.color_ramp.elements
    while len(marks) < len(stops):
        marks.new(0.5)
    for mark, (at, colour) in zip(marks, stops):
        mark.position, mark.color = at, (*colour, 1)
    return node


def noise(tree, scale, detail, roughness, vector):
    node = tree.nodes.new('ShaderNodeTexNoise')
    for name, value in (('Scale', scale), ('Detail', detail), ('Roughness', roughness)):
        node.inputs[name].default_value = value
    tree.links.new(vector, node.inputs['Vector'])
    return node


def burnt_metal():
    """Soot first, then bare rust, then grey ash where the paint burnt off completely."""
    m, tree, out = material('Burnt metal')
    link = tree.links.new
    shader = tree.nodes.new('ShaderNodeBsdfPrincipled')
    where = tree.nodes.new('ShaderNodeTexCoord').outputs['Object']
    large, fine = noise(tree, 1.7, 8, 0.62, where), noise(tree, 16, 8, 0.62, where)
    paint = ramp(tree, [(0.34, (0.012, 0.011, 0.011)), (0.47, (0.05, 0.038, 0.032)), (0.55, (0.20, 0.075, 0.028)), (0.66, (0.34, 0.27, 0.225))])
    dirt = ramp(tree, [(0.35, (0.35, 0.33, 0.32)), (0.7, (1.1, 1.05, 1))])
    link(large.outputs['Fac'], paint.inputs['Fac'])
    link(fine.outputs['Fac'], dirt.inputs['Fac'])
    mix = tree.nodes.new('ShaderNodeMix')
    mix.data_type, mix.blend_type = 'RGBA', 'MULTIPLY'
    mix.inputs[0].default_value = 0.9
    link(paint.outputs[0], mix.inputs[6])
    link(dirt.outputs[0], mix.inputs[7])
    link(mix.outputs[2], shader.inputs['Base Color'])
    bump = tree.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value, bump.inputs['Distance'].default_value = 0.5, 0.012
    link(fine.outputs['Fac'], bump.inputs['Height'])
    link(bump.outputs[0], shader.inputs['Normal'])
    shader.inputs['Roughness'].default_value, shader.inputs['Metallic'].default_value = 0.82, 0.15
    link(shader.outputs[0], out.inputs['Surface'])
    return m


def nothing():
    m, tree, out = material('No glass')
    tree.links.new(tree.nodes.new('ShaderNodeBsdfTransparent').outputs[0], out.inputs['Surface'])
    return m


def ember(at, strength, size):
    light = bpy.data.lights.new('Ember', 'POINT')
    light.energy, light.color, light.shadow_soft_size = strength, (1, 0.27, 0.045), size
    o = bpy.data.objects.new('Ember', light)
    scene.collection.objects.link(o)
    o.location = at
    return light


def smoke(at):
    """A box of fog. The maths inside it draws a plume that widens, leans with the wind and thins out with height."""
    half = Vector((4, 2.75, 3.5))
    mesh = bpy.data.meshes.new('Smoke')
    mesh.from_pydata([(x * half.x, y * half.y, z * half.z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)], [],
                     [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
    box = bpy.data.objects.new('Smoke', mesh)
    scene.collection.objects.link(box)
    box.location = at + Vector((1.1, 0.5, 3.1))
    m, tree, out = material('Smoke')
    mesh.materials.append(m)
    link = tree.links.new

    def do(operation, *values, clamp=False):
        node = tree.nodes.new('ShaderNodeMath')
        node.operation, node.use_clamp = operation, clamp
        for i, v in enumerate(values):
            if isinstance(v, (int, float)):
                node.inputs[i].default_value = v
            else:
                link(v, node.inputs[i])
        return node.outputs[0]

    where = tree.nodes.new('ShaderNodeTexCoord').outputs['Object']
    split = tree.nodes.new('ShaderNodeSeparateXYZ')
    link(where, split.inputs[0])
    height = do('ADD', split.outputs[2], 2.75)
    up = do('MAXIMUM', height, 0)
    x = do('SUBTRACT', do('ADD', split.outputs[0], 1.1), do('MULTIPLY', do('POWER', up, 1.25), 0.34))
    y = do('SUBTRACT', do('ADD', split.outputs[1], 0.5), do('MULTIPLY', up, 0.10))
    away = do('SQRT', do('ADD', do('MULTIPLY', x, x), do('MULTIPLY', y, y)))
    edge = do('SUBTRACT', 1, do('DIVIDE', away, do('ADD', 0.62, do('MULTIPLY', up, 0.27))), clamp=True)

    drift = tree.nodes.new('ShaderNodeMapping')
    drift.inputs['Scale'].default_value = (1, 1, 0.62)
    link(where, drift.inputs['Vector'])
    curls = noise(tree, 1.05, 7, 0.6, drift.outputs[0])
    curls.noise_dimensions = '4D'
    curls.inputs['Distortion'].default_value = 0.5

    body = do('SUBTRACT', do('ADD', do('MULTIPLY', edge, 0.62), curls.outputs['Fac']), 0.70, clamp=True)
    fade = do('MULTIPLY', do('MULTIPLY', do('ADD', height, 0.35), 1.6, clamp=True), do('SUBTRACT', 1, do('DIVIDE', up, 5.9), clamp=True))
    density = do('MULTIPLY', do('MULTIPLY', do('MULTIPLY', body, do('MULTIPLY', edge, 7, clamp=True)), fade), 17)
    volume = tree.nodes.new('ShaderNodeVolumePrincipled')
    volume.inputs['Color'].default_value = (0.62, 0.60, 0.58, 1)
    volume.inputs['Anisotropy'].default_value = 0.25
    link(density, volume.inputs['Density'])
    link(volume.outputs[0], out.inputs['Volume'])
    return drift, curls


metal, gone = burnt_metal(), nothing()
if not car.data.materials:
    car.data.materials.append(metal)
for i, old in enumerate(car.data.materials):
    car.data.materials[i] = gone if old and old.name.startswith(ask.glass) else metal

middle = sum((car.matrix_world @ Vector(corner) for corner in car.bound_box), Vector()) / 8
front, back = ember(middle + Vector((0.5, 0, -0.15)), 75, 0.35), ember(middle + Vector((2.1, 0, -0.2)), 26, 0.2)
drift, curls = smoke(middle)

os.makedirs(ask.out, exist_ok=True)
scene.render.image_settings.file_format = 'PNG'
for frame in range(ask.frames):
    t = frame / 12
    # Moving the noise down makes the smoke climb. The fourth number changes its shape on the way.
    drift.inputs['Location'].default_value = (-0.25 * t, 0, -0.62 * t)
    curls.inputs['W'].default_value = 0.12 * t
    # Three waves that never line up look like fire
    flicker = 1 + 0.16 * math.sin(t * 9.1) + 0.12 * math.sin(t * 14.7 + 1) + 0.08 * math.sin(t * 23.3 + 2)
    front.energy, back.energy = 75 * flicker, 26 * (2 - flicker)
    scene.render.filepath = os.path.join(os.path.abspath(ask.out), f'{frame:04d}.png')
    bpy.ops.render.render(write_still=True)
print('Burnt', ask.car)
