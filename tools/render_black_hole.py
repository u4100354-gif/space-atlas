"""Finish the ray-traced, scene-linear image in Blender 5.3 and save an editable compositor."""
from array import array
from pathlib import Path
import sys

import bpy

WIDTH, HEIGHT = 1440, 960
args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
if len(args) != 3:
    raise SystemExit('Usage: blender -b -P tools/render_black_hole.py -- rays.rgba cover.png scene.blend')
raw, png, blend = map(lambda arg: Path(arg).resolve(), args)
rays = array('f')
with raw.open('rb') as file:
    rays.fromfile(file, WIDTH * HEIGHT * 4)
    if file.read(1):
        raise ValueError('Unexpected extra input pixels')

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
image = bpy.data.images.new('Lensed accretion disk • scene-linear radiance', WIDTH, HEIGHT, float_buffer=True)
image.pixels.foreach_set(rays)
image.pack()
scene.render.resolution_x = WIDTH
scene.render.resolution_y = HEIGHT
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.color_mode = 'RGB'
scene.render.filepath = '//black-hole.png'
scene.render.engine = 'BLENDER_EEVEE'
scene.view_settings.view_transform = 'AgX'
scene.view_settings.exposure = .22
bpy.ops.object.camera_add(location=(0, 0, 4))
scene.camera = bpy.context.object

comp = bpy.data.node_groups.new('Atlas | photographic finish', 'CompositorNodeTree')
scene.compositing_node_group = comp
comp.interface.new_socket(name='Image', in_out='OUTPUT', socket_type='NodeSocketColor')
source = comp.nodes.new('CompositorNodeImage')
source.image = image
source.label = 'Schwarzschild ray trace (packed HDR)'
source.location = (-440, 30)
glare = comp.nodes.new('CompositorNodeGlare')
glare.label = 'Optical scatter'
for key, value in {'Type': 'Fog Glow', 'Quality': 'High', 'Threshold': .32, 'Strength': .36, 'Size': .51}.items():
    glare.inputs[key].default_value = value
output = comp.nodes.new('NodeGroupOutput')
comp.links.new(source.outputs['Image'], glare.inputs['Image'])
comp.links.new(glare.outputs['Image'], output.inputs['Image'])
output.location = (310, 30)

bpy.ops.wm.save_as_mainfile(filepath=str(blend), compress=True)
scene.render.filepath = str(png)
bpy.ops.render.render(write_still=True)
