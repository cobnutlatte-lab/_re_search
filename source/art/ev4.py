import random
src=open('p.py').read();exec(src[:src.index("J=dict(")])
def knob():
  # 2010년대 빌라 방문: 스테인리스 원통형 손잡이. 바깥쪽이라 가운데에 비상용 구멍만 있다
  s=reset();wl(.5);E=empty((0,0,0));st=M('#c9ccca',1,.24);dk=M('#15181a',.3,.5);wd=M('#d9d2c4',0,.55)
  box((2.0,.14,3.0),(0,.12,0),wd,E,bev=.02);quad([(-.98,.048,-1.48),(.98,.048,-1.48),(.98,.048,1.48),(-.98,.048,1.48)],M('',0,.55,'door.png'),E)
  P=[(0,-.0),(.66,.0),(.66,.05),(.6,.11),(.3,.14),(.25,.2),(.24,.42),(.3,.5),(.44,.58),(.5,.72),(.5,.95),(.46,1.05),(.36,1.09),(0,1.1)];n=96
  v=[(r*math.cos(i*2*math.pi/n),.05-z,r*math.sin(i*2*math.pi/n)) for r,z in P for i in range(n)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]
  o=obj('k',v,f,st,par=E,smooth=True);q=o.modifiers.new('b','BEVEL');q.width=.015;q.segments=3
  cyl(.12,.02,(0,-1.05,0),(H,0,0),M('#a9adab',1,.35),E,v=64);cyl(.035,.03,(0,-1.055,0),(H,0,0),dk,E,v=32)
  light((-4,-4,4),420,1.6);light((4,-3,1),170,.5,3);cam(s,(-2.6,-7.0,1.8),(0,-.15,-.02),58,760,900);go(s,'knob')
def fpen():
  s=reset();wl(.5);E=empty((0,0,33));bk=M('#16222c',0,.1);gd=M('#cda75a',1,.2);cp=empty((0,0,16));cp.parent=E;cp.location=(.35,-.95,0)
  def rod(r1,r2,x1,x2,m,p):bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=x2-x1,location=((x1+x2)/2,0,0),rotation=(0,H,0),vertices=64);return last(m,p)
  rod(.15,.19,-2.2,-1.2,bk,E);rod(.19,.19,-1.2,.35,bk,E);bpy.ops.mesh.primitive_uv_sphere_add(radius=.15,location=(-2.2,0,0),segments=48,ring_count=24);last(bk,E)
  rod(.195,.195,.35,.43,gd,E);rod(.15,.115,.43,1.1,bk,E);rod(.125,.125,1.1,1.14,gd,E)
  N=24;V=[];F=[]
  for i in range(N+1):
    t=i/N;w=.115*(1+.5*math.sin(t*2.2))*(1-t)**.62 if t<1 else 0
    for k in range(9):a=(k/8-.5)*2;V.append((1.12+t*.85,a*w,.1-.05*a*a*(1-t)-.07*t))
  F=[(i*9+k,i*9+k+1,(i+1)*9+k+1,(i+1)*9+k) for i in range(N) for k in range(8)];o=obj('nib',V,F,gd,par=E,smooth=True);q=o.modifiers.new('s','SOLIDIFY');q.thickness=.015
  box((.55,.008,.012),(1.6,0,.09),bk,E);cyl(.022,.03,(1.36,0,.1),(0,0,0),bk,E,v=20)
  rod(.21,.23,-1.1,.55,bk,cp);rod(.235,.235,.4,.55,gd,cp);bpy.ops.mesh.primitive_uv_sphere_add(radius=.21,location=(-1.1,0,0),segments=48,ring_count=24);last(bk,cp);box((1.05,.09,.04),(-.45,0,.27),gd,cp,bev=.015);bpy.ops.mesh.primitive_uv_sphere_add(radius=.075,location=(.1,0,.26));last(gd,cp)
  lights();cam(s,(0,-2.8,10.5),(-.1,-.3,0),46,900,760);go(s,"fpen")
import sys
for a in sys.argv[1:]:dict(knob=knob,fpen=fpen)[a]()
