"""Blender (pip bpy) helper kit for prop renders. Import it from a props file:
  from kit import *   then write  def myprop(): s=reset(); ...; cam(...); go(s,'myprop')
Env: TEX = texture folder (default ./tex), REN = render output folder (default ./ren).
Renders are transparent PNGs, white world light; run xerox.py on them afterwards."""
import bpy,bmesh,math,random,sys
from mathutils import Vector,noise,Matrix
import os
T=os.environ.get('TEX','tex')+'/'
OUT=os.environ.get('REN','ren')
def reset():
  bpy.ops.wm.read_factory_settings(use_empty=True)
  s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.samples=40;s.cycles.use_denoising=True;s.cycles.max_bounces=5
  s.render.film_transparent=True;s.view_settings.view_transform='Standard';s.render.threads_mode='AUTO'
  w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True
  bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground');bg.inputs[0].default_value=(1,1,1,1);bg.inputs[1].default_value=.12
  return s
def mat(col=.5,met=0,rough=.4,img=None,vcol=None):
  m=bpy.data.materials.new('m');m.use_nodes=True;n=m.node_tree;b=next(x for x in n.nodes if x.type=='BSDF_PRINCIPLED')
  b.inputs['Base Color'].default_value=(col,col,col,1);b.inputs['Metallic'].default_value=met;b.inputs['Roughness'].default_value=rough
  if img:
    t=n.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+img);n.links.new(t.outputs[0],b.inputs['Base Color'])
  if vcol:
    t=n.nodes.new('ShaderNodeVertexColor');t.layer_name=vcol;n.links.new(t.outputs[0],b.inputs['Base Color'])
  return m
def obj(name,v,f,m,uv=None,smooth=False,par=None,col=None):
  me=bpy.data.meshes.new(name);me.from_pydata(v,[],f);me.materials.append(m)
  if uv:
    l=me.uv_layers.new()
    for lp in me.loops:l.data[lp.index].uv=uv[lp.vertex_index]
  if col:
    a=me.color_attributes.new('c','FLOAT_COLOR','POINT')
    for i,c in enumerate(col):a.data[i].color=(c,c,c,1)
  if smooth:
    for p in me.polygons:p.use_smooth=True
  o=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(o)
  if par:o.parent=par
  return o
def empty(rot=(0,0,0)):
  o=bpy.data.objects.new('e',None);bpy.context.collection.objects.link(o);o.rotation_euler=[math.radians(x) for x in rot];return o
def last(m,par=None,smooth=True,bev=0):
  o=bpy.context.object;o.data.materials.append(m)
  if par:o.parent=par
  if smooth and o.type=='MESH':
    for p in o.data.polygons:p.use_smooth=True
    o.data.set_sharp_from_angle(angle=.7)
  if bev:
    b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=4
  return o
def cyl(r,d,loc,rot,m,par=None,v=96,bev=0):
  bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=d,location=loc,rotation=rot,vertices=v);return last(m,par,True,bev)
def tor(R,r,loc,rot,m,par=None):
  bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,location=loc,rotation=rot,major_segments=96,minor_segments=24);return last(m,par)
def box(s,loc,m,par=None,rot=(0,0,0),bev=0):
  bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot);o=bpy.context.object;o.scale=s;bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);return last(m,par,False,bev)
def light(loc,e,sz,sy=None,tgt=(0,0,0)):
  l=bpy.data.lights.new('l','AREA');l.energy=e;l.size=sz
  if sy:l.shape='RECTANGLE';l.size_y=sy
  o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def cam(s,loc,tgt,lens,w,h):
  c=bpy.data.cameras.new('c');c.lens=lens;o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler();s.camera=o;s.render.resolution_x=w;s.render.resolution_y=h
def go(s,n):s.render.filepath=os.path.abspath(f'{OUT}/{n}.png');bpy.ops.render.render(write_still=True)
H=math.pi/2
def wl(x):
  for n in bpy.context.scene.world.node_tree.nodes:
    if n.type=='BACKGROUND':n.inputs[1].default_value=x

