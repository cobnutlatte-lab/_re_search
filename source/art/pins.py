src=open('p.py').read();exec(src[:src.index("J=dict(")])
from bpy_extras.object_utils import world_to_camera_view as wv
import json
def push():
  s=reset();wl(.35);m=M('#c4120a',0,.12);E=empty((-38,26,0))
  # 원판, 잘록한 목, 둥근 머리를 한 번에 돌려 깎은 모양
  P=[(0,0),(.98,0),(1.04,.06),(1.02,.16),(.8,.24),(.46,.32),(.36,.46),(.35,.78),(.42,.95),(.62,1.06),(.78,1.17),(.8,1.3),(.72,1.42),(.5,1.5),(.2,1.53),(0,1.535)]
  n=96;v=[(r*math.cos(i*2*math.pi/n),r*math.sin(i*2*math.pi/n),z) for r,z in P for i in range(n)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]
  o=obj('p',v,f,m,par=E,smooth=True);q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2
  light((-3,4,6),330,1.4);light((4,2,4),160,.4,2.5);cam(s,(0,-.6,9),(.3,.45,.4),62,360,360);go(s,'pin')
def ball():
  s=reset();wl(.35);m=M('#d8200c',0,.1);st=M('#b9b3ac',1,.22);a=Vector((-.95,.95,1.55));t=Vector((.75,-.75,0));d=t-a
  bpy.ops.mesh.primitive_uv_sphere_add(radius=.52,location=a,segments=64,ring_count=40);last(m)
  bpy.ops.mesh.primitive_cylinder_add(radius=.062,depth=d.length,location=(a+t)/2,rotation=d.to_track_quat('Z','Y').to_euler(),vertices=32);last(st)
  light((-3,4,6),330,1.4);light((4,2,4),200,.5,3);cam(s,(0,0,10),(-.1,.1,0),62,360,360);bpy.context.view_layer.update();q=wv(s,s.camera,t);json.dump([q.x,1-q.y],open('tip.json','w'));go(s,'ball')
def tape():
  s=reset();wl(.4);import numpy as np
  from PIL import Image
  R=np.random.default_rng(4);w,h=1200,560;x=np.ones((h,w,3))*np.array([158,30,30]);x+=R.normal(0,9,(h,w,1));x[::3]*=.95;x[:,::3]*=.96
  b=np.asarray(Image.fromarray((R.random((9,18))*255).astype('u1')).resize((w,h),3))/255.;x*=(.9+.2*b)[...,None];Image.fromarray(np.clip(x,0,255).astype('u1')).save('tex/tape.png')
  nx,ny=240,110;V=[];uv=[];F=[];rj=random.Random(3);jl=[rj.uniform(0,.045) for _ in range(ny+1)];jr=[rj.uniform(0,.045) for _ in range(ny+1)]
  for j in range(ny+1):
    for i in range(nx+1):
      u=i/nx;t=j/ny;X=(u-.5)*3.6;Y=(t-.5)*1.45
      if i==0:X+=jl[j-j%4]+.03*((j%4)/4)
      if i==nx:X-=jr[j-j%4]+.03*((j%4)/4)
      Z=.03*noise.noise(Vector((X*1.4,Y*1.6,2)))
      for(px,py,ax,am,wd,ln) in((.05,.05,1.25,.3,.075,.85),(-.35,-.2,.55,.17,.07,.6),(-.62,-.35,1.0,.13,.06,.5),(.42,-.32,-.45,.16,.08,.6),(-.2,.42,-.35,.12,.06,.55),(.75,.25,.3,.07,.09,.8)):
        c,q=math.cos(ax),math.sin(ax);l=(X-px)*c+(Y-py)*q;p=-(X-px)*q+(Y-py)*c;Z+=am*math.exp(-(p/wd)**2)*math.exp(-(l/ln)**4)*(1+.25*math.sin(l*7))
      Y2=Y+.24*abs(X)*.55-.12*math.exp(-(X/.35)**2);X2=X*.97-.05*math.exp(-((X-.1)/.3)**2);V.append((X2,Y2,Z));uv.append((u,t))
  F=[(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]
  obj('t',V,F,M('',0,.42,'tape.png'),uv=uv,smooth=True);light((-4,3,2.6),420,1);light((4,-2,5),110,2);cam(s,(0,0,10),(0,.12,0),72,760,400);go(s,'tape')
push()
