src=open('p.py').read();exec(src[:src.index("J=dict(")])
def coat():
  s=reset();wl(.42);wool=M('',0,.95,'wool.png');bt=M('#2a1a10',0,.25);mt=M('#b9c0c2',1,.25);wd=M('#8a5f37',0,.45);lin=M('#5c2d2a',0,.55)
  # 반쪽 윤곽 (오른쪽): 어깨, 소매, 밑단
  body=[(0,3.05),(.42,3.12),(.8,2.98),(1.28,2.72),(1.32,1.2),(1.42,-.6),(1.62,-3.0),(0,-3.12)]
  slv=[(1.02,2.86),(1.34,2.66),(1.66,2.1),(1.92,.9),(2.06,-.55),(1.58,-.68),(1.46,.5),(1.22,1.75)]
  from mathutils.geometry import intersect_point_line
  def inside(p,P):
    c=False;j=len(P)-1
    for i in range(len(P)):
      if (P[i][1]>p[1])!=(P[j][1]>p[1]) and p[0]<(P[j][0]-P[i][0])*(p[1]-P[i][1])/(P[j][1]-P[i][1])+P[i][0]:c=not c
      j=i
    return c
  def dist(p,P):
    m=9
    for i in range(len(P)):
      a=Vector(P[i]);b=Vector(P[(i+1)%len(P)]);q=Vector(p);t=max(0,min(1,(q-a).dot(b-a)/max((b-a).length_squared,1e-6)));m=min(m,(q-a-(b-a)*t).length)
    return m
  def near(p,P):
    m=9;r=p
    for i in range(len(P)):
      a=Vector(P[i]);b=Vector(P[(i+1)%len(P)]);q=Vector(p);t=max(0,min(1,(q-a).dot(b-a)/max((b-a).length_squared,1e-6)));c=a+(b-a)*t
      if (q-c).length<m:m=(q-c).length;r=c
    return m,r
  def sheet(P,z0,fold,name,st=.032,pf=.28):
    xs=[p[0] for p in P];ys=[p[1] for p in P];nx=int((max(xs)-min(xs))/st)+3;ny=int((max(ys)-min(ys))/st)+3;V=[];uv=[];ok=[]
    for j in range(ny+1):
      for i in range(nx+1):
        x=min(xs)+(i-1)*st;y=min(ys)+(j-1)*st;ins=inside((x,y),P);d,c=near((x,y),P);ok.append(2 if ins else 1 if d<st*1.5 else 0)
        if not ins:x,y=c;d=0
        V.append((x,y,z0+pf*(1-math.exp(-d/.16))+fold(x,y)*min(1,d/.12)));uv.append((x*.17+.5,y*.17+.5))
    F=[f for j in range(ny) for i in range(nx) for a in[j*(nx+1)+i] for f in[(a,a+1,a+nx+2,a+nx+1)] if all(ok[k] for k in f) and any(ok[k]==2 for k in f)]
    return obj(name,V,F,wool,uv=uv,smooth=True)
  def fb(x,y):
    k=max(0,min(1,(1.6-y)/4.5));return .085*k*math.sin(x*7.5+1.2*noise.noise(Vector((x*.8,y*.5,1))))+.05*noise.noise(Vector((x*1.7,y*.7,4)))+.03*noise.noise(Vector((x*4,y*2.2,2)))
  def fs(x,y):return .06*math.sin((y*4.2+x*2.6)+2*noise.noise(Vector((x,y,3))))*(1 if y<1.6 else .4)+.03*noise.noise(Vector((x*3,y*3,8)))
  mir=lambda P:[(-x,y) for x,y in P][::-1]
  sheet(slv,-.12,fs,'sr');sheet(mir(slv),-.12,fs,'sl')
  L=[(-1.62,-3.0),(-1.42,-.6),(-1.32,1.2),(-1.28,2.72),(-.8,2.98),(-.42,3.12),(.1,2.0),(.3,1.5),(.3,-3.08)]
  Rr=[(-.2,-3.12),(1.62,-3.0),(1.42,-.6),(1.32,1.2),(1.28,2.72),(.8,2.98),(.42,3.12),(-.1,2.0),(-.2,1.5)]
  sheet(Rr,0,fb,'br');sheet(L,.13,fb,'bl')
  # 깃
  for m in(1,-1):
    P=[(.4,3.14),(.62,3.16),(.98,2.62),(.7,2.42),(.86,2.2),(.2,1.42),(.08,1.62),(.2,2.3)];P=P if m>0 else mir(P);sheet(P,.3 if m>0 else .38,lambda x,y:.012*noise.noise(Vector((x*3,y*3,5))),'lp',.026,.1)
  sheet([(-.42,3.2),(.42,3.2),(.3,2.86),(-.3,2.86)],-.05,lambda x,y:0,'nk',.03,.08).data.materials[0]=lin
  for y in(1.1,.25,-.6):cyl(.115,.06,(.06,y,.5),(0,0,0),bt,v=40,bev=.02);tor(.095,.018,(.06,y,.53),(0,0,0),bt)
  for m in(1,-1):sheet([(m*.62,-.72),(m*1.16,-.66),(m*1.18,-.9),(m*.64,-.96)] if m>0 else [(-1.18,-.9),(-1.16,-.66),(-.62,-.72),(-.64,-.96)],.3 if m>0 else .42,lambda x,y:0,'pk',.026,.07)
  tor(.26,.035,(0,3.78,.1),(0,0,0),mt);box((.07,.35,.07),(0,3.36,.1),mt);box((1.5,.16,.12),(0,3.16,-.02),wd,bev=.05)
  bpy.ops.mesh.primitive_plane_add(size=.5,location=(-.12,3.74,.1));bpy.context.object.hide_render=True
  light((-5,4,5),640,1.6);light((5,-1,3),150,.6,4);cam(s,(0,-2.2,15.5),(0,.35,0),62,780,1120);go(s,'coat')
def ash():
  s=reset();wl(.55);g=M('#dfeaea',0,.04);b=next(x for x in g.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Transmission Weight'].default_value=.86;b.inputs['IOR'].default_value=1.48;s.cycles.max_bounces=10;s.cycles.samples=90
  P=[(0,.1),(.95,.12),(1.05,.2),(1.12,.62),(1.2,.7),(1.5,.7),(1.58,.62),(1.5,.08),(1.42,0),(0,0)];n=128;V=[]
  for r_,z in P:
    for i in range(n):
      a=i*2*math.pi/n;q=min(abs((a-k*math.pi*2/3+math.pi)%(2*math.pi)-math.pi) for k in range(3));zz=z-(.16*math.exp(-(q/.11)**2) if z>.5 else 0);V.append((r_*math.cos(a),r_*math.sin(a),zz))
  F=[(j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i) for j in range(len(P)-1) for i in range(n)];o=obj('a',V,F[::-1],g,smooth=True);m=o.modifiers.new('b','BEVEL');m.width=.03;m.segments=3;m.limit_method='ANGLE'
  light((-3,-3,5),420,1.4);light((4,-1,2),260,.4,3);light((0,4,3),240,3,.6);cam(s,(0,-4.6,4.4),(0,0,.25),52,900,760);go(s,'ash')
def key():
  # 요즘 여관 열쇠: 납작한 핀 열쇠와 아크릴 꼬리표
  s=reset();wl(.5);E=empty((0,0,-24));ni=M('#c3c6c4',1,.27);dk=M('#8b8f8e',1,.4);T=empty((0,0,12));tg=M('',0,.35,'tag.png')
  P=[]
  for i in range(49):
    a=math.radians(28+i*304/48);P.append((.62*math.cos(a)*1.02,.58*math.sin(a)))
  P+=[(.62,-.24),(1.05,-.24),(1.13,-.13),(1.25,-.13),(1.34,-.02),(1.45,-.12),(1.56,-.12),(1.66,-.0),(1.78,-.14),(1.9,-.14),(2.0,-.03),(2.11,-.11),(2.22,-.11),(2.34,-.0),(2.56,.13),(2.46,.24),(.62,.24)]
  n=len(P);V=[(x,y,.02) for x,y in P]+[(x,y,.12) for x,y in P];F=[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
  o=obj('k',V,F,ni,par=E);c=bpy.data.objects.new('c',None)
  bpy.ops.mesh.primitive_cylinder_add(radius=.15,depth=1,location=(-.36,0,.07),vertices=64);h=bpy.context.object;h.parent=E;h.hide_render=True;m=o.modifiers.new('h','BOOLEAN');m.object=h;m.operation='DIFFERENCE'
  q=o.modifiers.new('b','BEVEL');q.width=.018;q.segments=3;q.limit_method='ANGLE'
  box((1.72,.05,.012),(1.5,.08,.122),dk,E);box((1.55,.03,.012),(1.45,.17,.122),dk,E);rbox(.52,.34,.012,.1,dk,E,.118).location=(.16,0,0)
  tor(.36,.03,(-.62,.05,.13),(0,0,0),M('#b9c0c2',1,.2),E)
  T.location=(-1.75,-.05,0);rbox(2.2,1.14,.1,.2,M('#8f2a20',0,.3),T);quad([(-.95,-.49,.106),(.95,-.49,.106),(.95,.49,.106),(-.95,.49,.106)],tg,T)
  lights();cam(s,(0,-3.4,9.6),(-.35,-.1,0),50,960,680);go(s,'key')
def book2(im,n):
  t=open('props_library.py').read();a=t.index('def book()');b=t.index('def pencil()');c=t[a:b].replace("'nba.png'","'ga.png'").replace("'nbb.png'",f"'{im}'").replace("mat(.03,0,.3)","M('#1f3a38',0,.45)").replace("s,'book'",f"s,'{n}'").replace('1500,1150','1000,767');g=dict(globals());exec(c,g);g['book']()
for a in sys.argv[1:]:{'coat':coat,'ash':ash,'key':key,'g0':lambda:book2('gb0.png','guest0'),'g1':lambda:book2('gb1.png','guest1')}[a]()
