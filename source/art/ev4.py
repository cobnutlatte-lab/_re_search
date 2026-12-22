src=open('p.py').read();exec(src[:src.index("J=dict(")])
def knob():
  s=reset();wl(.45);E=empty((0,0,0));br=M('#b08a4a',1,.28);dk=M('#1a1510',.6,.5);wd=M('#6a4a33',0,.6)
  o=box((2.0,.14,3.0),(0,.12,0),wd,E,bev=.02)
  for x in(-.55,.5):box((.02,.02,3.0),(x,.045,0),M('#513826',0,.8),E)
  box((.95,.07,2.1),(0,.02,-.1),br,E,bev=.09)
  P=[(0,.0),(.3,.0),(.3,.09),(.17,.13),(.15,.4),(.24,.5),(.46,.62),(.55,.8),(.52,1.0),(.36,1.12),(.15,1.16),(0,1.165)];n=80
  v=[(r*math.cos(i*2*math.pi/n),-z,.35+r*math.sin(i*2*math.pi/n)) for r,z in P for i in range(n)];f=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)]
  o=obj('k',v,f,br,par=E,smooth=True);q=o.modifiers.new('s','SUBSURF');q.levels=q.render_levels=2
  cyl(.11,.05,(0,-.03,-.55),(H,0,0),dk,E,v=32);box((.09,.05,.3),(0,-.03,-.75),dk,E,bev=.02)
  for z in(.82,-1.02):cyl(.05,.03,(0,-.03,z),(H,0,0),dk,E,v=20)
  light((-4,-4,4),420,1.6);light((4,-3,1),170,.5,3);cam(s,(-2.4,-7.2,2.0),(0,-.15,-.02),58,760,900);go(s,'knob')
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
fpen()
