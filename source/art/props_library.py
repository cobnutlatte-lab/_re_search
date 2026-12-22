"""Prop library: every prop made for the text-layout pages (clock, tickets, whistle, cigarette, open notebook, pencil, coins,
10-yen coins, faucet, toilet roll, kerosene lamp, arcade stick, school buttons, pocket watch, manuscript ...).
usage: TEX=../assets/tex REN=ren python3 props_library.py clock whistle ...   (names = keys of J at the bottom)
Copy a function and change it for a new prop."""
from kit import *
def clock():
  s=reset();E=empty((0,0,-30));blk=mat(.03,.2,.22);ch=mat(.7,1,.18);wh=mat(img='face.png',rough=.7)
  cyl(1.06,.62,(0,0,0),(H,0,0),blk,E,bev=.05)
  tor(1.02,.07,(0,-.33,0),(H,0,0),ch,E);tor(1.06,.03,(0,.2,0),(H,0,0),ch,E)
  n=96;v=[(0,-.335,0)]+[(.97*math.cos(i*2*math.pi/n),-.335,.97*math.sin(i*2*math.pi/n)) for i in range(n)]
  obj('f',v,[(0,1+i,1+(i+1)%n) for i in range(n)],wh,uv=[(.5+x/1.94,.5+z/1.94) for x,_,z in v],par=E)
  def hand(a,L,w,y):
    a=math.radians(a);box((w,.02,L*1.2),(math.sin(a)*L*.42,y,math.cos(a)*L*.42),blk,E,(0,a,0))
  hand(242.5,.5,.085,-.38);hand(30,.78,.055,-.42);cyl(.075,.12,(0,-.39,0),(H,0,0),blk,E)
  cyl(.2,.16,(0,0,1.1),(0,0,0),ch,E,bev=.03);cyl(.085,3.2,(0,0,2.6),(0,0,0),ch,E);cyl(.13,.1,(0,0,1.5),(0,0,0),blk,E,bev=.02)
  light((-3,-5,3),330,2.5);light((4,-2,0),260,.5,4);light((0,0,6),150,2)
  cam(s,(0,-8.5,-1.6),(0,0,.95),62,1000,1700);go(s,'clock')
def ticket(n,img,rot,notch):
  s=reset();E=empty(rot);W,Hh,t=2.3,1.2,.035
  pts=[(-W/2,-Hh/2),(notch-.09,-Hh/2)]+[(notch-.09,-Hh/2+.13)]+[(notch+.09*math.cos(a),-Hh/2+.13+.09*math.sin(a)) for a in [math.pi*(1-i/12) for i in range(1,12)]]+[(notch+.09,-Hh/2+.13),(notch+.09,-Hh/2),(W/2,-Hh/2),(W/2,Hh/2),(-W/2,Hh/2)]
  N=len(pts);v=[(x,y,t) for x,y in pts]+[(x,y,-t) for x,y in pts];uv=[(.5+x/W,.5+y/Hh) for x,y in pts]*2
  obj('t',v,[tuple(range(N))],mat(img=img,rough=.8),uv=uv,par=E)
  obj('u',v,[tuple(range(2*N-1,N-1,-1))]+[(i,N+i,N+(i+1)%N,(i+1)%N) for i in range(N)],mat(.12,rough=.9),par=E)
  light((-3,-3,6),420,3);light((4,3,2),60,1);cam(s,(0,-2.2,7.5),(0,0,0),80,1100,800);go(s,n)
def whistle():
  s=reset();E=empty((62,0,-24));ch=mat(.75,1,.14);dk=mat(.02,0,.5)
  # profile in xy
  P=[(.62*math.cos(a),.62*math.sin(a)) for a in [math.radians(90+i*(255/60)) for i in range(61)]]
  P=[(x,y) for x,y in P]+[(.75,-.02),(.95,.16),(2.1,.3),(2.1,.62)]
  N=len(P);d=.4;v=[(x,y,d) for x,y in P]+[(x,y,-d) for x,y in P]
  o=obj('w',v,[tuple(range(N)),tuple(range(2*N-1,N-1,-1))]+[(i,N+i,N+(i+1)%N,(i+1)%N) for i in range(N)],ch,par=E)
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
  for p in o.data.polygons:p.use_smooth=True
  o.data.set_sharp_from_angle(angle=.5)
  b=o.modifiers.new('b','BEVEL');b.width=.045;b.segments=4;b.limit_method='ANGLE'
  bpy.ops.mesh.primitive_cube_add(size=1,location=(.72,.62,0));c=bpy.context.object;c.scale=(.28,.5,.62);c.parent=E;c.hide_render=True;c.data.materials.append(dk)
  q=o.modifiers.new('q','BOOLEAN');q.object=c;q.operation='DIFFERENCE';q.solver='EXACT'
  cyl(.30,.03,(0,0,.415),(0,0,0),ch,E,bev=.012);tor(.42,.022,(0,0,.41),(0,0,0),ch,E)
  tor(.12,.035,(-.68,.12,0),(H,0,0),ch,E);tor(.26,.03,(-.98,.16,0),(0.5,0.2,0),ch,E)
  # cord
  K=[(-1.2,.2,0),(-1.7,.5,.1),(-2.2,.2,0),(-2.3,-.7,0),(-1.5,-1.35,0),(-.3,-1.45,.1),(.9,-1.2,0),(1.9,-1.5,0),(2.7,-2.1,0)]
  K=[Vector(k) for k in K];path=[]
  for i in range(len(K)-1):
    a,b_,c_,e=K[max(i-1,0)],K[i],K[i+1],K[min(i+2,len(K)-1)]
    for j in range(60):
      t=j/60;path.append(.5*((2*b_)+(c_-a)*t+(2*a-5*b_+4*c_-e)*t*t+(3*b_-a-3*c_+e)*t**3))
  cm=mat(.35,0,.6)
  for ph in (0,2.094,4.189):
    cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=.042;sp=cu.splines.new('POLY');sp.points.add(len(path)-1);L=0
    for i,p in enumerate(path):
      tn=(path[min(i+1,len(path)-1)]-path[max(i-1,0)]).normalized();L+=(p-path[i-1]).length if i else 0
      u=tn.cross(Vector((0,0,1))).normalized();w=u.cross(tn);a=L*13+ph;q_=p+(u*math.cos(a)+w*math.sin(a))*.042
      sp.points[i].co=(*q_,1)
    oc=bpy.data.objects.new('c',cu);bpy.context.collection.objects.link(oc);cu.materials.append(cm);oc.parent=E
  light((-3,-4,5),420,2);light((4,-3,1),260,.5,4);light((0,3,4),200,3,.6)
  cam(s,(0,-9,2.2),(.1,0,-.15),60,1400,1100);go(s,'whistle')
def cig():
  s=reset();E=empty((0,0,0));random.seed(3);R=.2;nL,nA=520,72;L0,L1,LA=1.25,4.3,1.75
  v=[];f=[];c=[];tot=L1+LA
  pos=Vector((0,0,0));ang=0;prev=0
  for i in range(nL+1):
    x=tot*i/nL;ds=x-prev;prev=x
    if x>L1:
      k=(x-L1)/LA;ang=-.62*k**1.2
    pos=pos+Vector((math.cos(ang),0,math.sin(ang)))*ds
    nrm=Vector((-math.sin(ang),0,math.cos(ang)));
    for j in range(nA):
      a=2*math.pi*j/nA;dr=0;col=.9
      P=Vector((x*1.0,math.cos(a)*R,math.sin(a)*R))
      if x<L0:
        col=.34 if noise.noise(P*16)<.22 else .75
        if x>L0-.06:col=.05
      elif x>L1:
        k=(x-L1)/LA;dr=noise.fractal(P*7,1,2,5)*.05-.015-.05*max(0,(k-.85)/.15)
        if noise.noise(Vector((x*9,math.cos(a)*1.2,math.sin(a)*1.2)))>.28:dr-=.035
        col=.32+.5*noise.noise(P*9)+.15*k
        if k<.07+.05*noise.noise(P*8):col=.01
      elif noise.noise(P*Vector((1,1,1)) if 0 else P*5)>.45:col=.8
      r=R+dr
      if i==0 or i==nL:r*=.94 if i==0 else .5
      v.append(pos+Vector((0,1,0))*math.cos(a)*r+nrm*math.sin(a)*r);c.append(max(0,min(1,col)))
  for i in range(nL):
    for j in range(nA):
      a=i*nA+j;b=i*nA+(j+1)%nA;f.append((a,b,b+nA,a+nA))
  f.append(tuple(range(nA)));f.append(tuple(range(nL*nA+nA-1,nL*nA-1,-1)))
  o=obj('c',[tuple(p) for p in v],f,mat(rough=.85,vcol='c'),par=E,smooth=True,col=c)
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(o.data);bm.free()
  light((2,-3,6),430,1.2);light((7,-2,2),60,1)
  cam(s,(3,-11,1.5),(2.95,0,-.2),62,1700,560);go(s,'cig')
def book():
  s=reset();E=empty((0,0,14));W,Hh=1.8,2.6
  def prof(u,k):return .30*k*(math.sin(min(u*3.2,1)*H))**.8*(1-.55*u)+.02
  nx,ny=50,50
  for sd,img in ((-1,'nba.png'),(1,'nbb.png')):
    for k in range(9):
      kk=(k+1)/9;ww=W*(.955+.045*(1-kk))+random.Random(k*7+sd).uniform(-.02,.02);v=[];uv=[];f=[]
      for i in range(nx+1):
        for j in range(ny+1):
          u=i/nx;t=j/ny;z=prof(u,kk)+.015*noise.noise(Vector((u*3,t*3,k*.2)))*u
          x=sd*u*ww;y=(t-.5)*Hh
          if k==8:
            z+=.10*u*u*(.4+t*.6)
            q=(u-.72)/.28+(.28-t)/.28-1 if sd>0 else -1
            if q>0: z+=.42*q*q;x-=sd*.16*q*q;y+=.16*q*q
          v.append((x,y,z));uv.append((u if sd>0 else 1-u,t))
      for i in range(nx):
        for j in range(ny):a=i*(ny+1)+j;f.append((a,a+ny+1,a+ny+2,a+1) if sd>0 else (a,a+1,a+ny+2,a+ny+1))
      obj('p',v,f,mat(img=img,rough=.9) if k==8 else mat(.8 if k%2 else .25,rough=.9),uv=uv,par=E,smooth=True)
  box((2*W+.16,Hh+.14,.05),(0,0,-.02),mat(.03,0,.3),E,bev=.02)
  light((-5,2,4.5),430,1.5);light((4,-4,4),90,2)
  cam(s,(0,-5.6,7.6),(0,-.05,0),62,1500,1150);go(s,'book')
def pencil():
  s=reset();E=empty((0,0,0));dk=mat(.02,0,.16);wd=mat(.8,0,.8);ld=mat(.02,0,.35);br=mat(.7,1,.2)
  cyl(.17,4.4,(0,0,0),(0,H,0),dk,E,v=6);
  bpy.ops.mesh.primitive_cone_add(radius1=.165,radius2=.05,depth=.62,location=(2.51,0,0),rotation=(0,H,0),vertices=48);last(wd,E)
  bpy.ops.mesh.primitive_cone_add(radius1=.05,radius2=.008,depth=.2,location=(2.92,0,0),rotation=(0,H,0),vertices=32);last(ld,E)
  cyl(.172,.06,(-1.95,0,0),(0,H,0),br,E,v=6);cyl(.172,.03,(-1.83,0,0),(0,H,0),br,E,v=6)
  light((-1,-2,4),160,.5,3);light((2,3,3),120,3,.4);light((0,-5,1),40,3,.3)
  cam(s,(.3,-3.5,9),(.42,0,0),60,1500,300);go(s,'pencil')
def coin(n,rot):
  s=reset();E=empty(rot);m=mat(.75,1,.24)
  cyl(1,.14,(0,0,0),(0,0,0),m,E,v=128,bev=.025);tor(.93,.035,(0,0,.07),(0,0,0),m,E)
  fn=bpy.data.fonts.load('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc')
  for txt,sz,y in (('100',1.0,.08),('★',.34,-.55)):
    c=bpy.data.curves.new('t','FONT');c.body=txt;c.font=fn;c.size=sz;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.04;c.bevel_depth=.012;c.materials.append(mat(.02,.3,.35))
    o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);o.location=(0,y,.075);o.parent=E
  light((-4,-1,5),300,1.2);light((3,4,4),220,.5,3);light((0,-5,3),60,3,.5);cam(s,(0,-4,7),(0,0,0),85,600,600);go(s,n)

def faucet():
  s=reset();E=empty((0,0,28));ch=mat(.75,1,.13);dk=mat(.03,0,.3)
  cyl(.62,.1,(-2.0,0,0),(0,H,0),ch,E,bev=.04);cyl(.24,1.6,(-1.2,0,0),(0,H,0),ch,E);cyl(.36,.3,(-.62,0,0),(0,H,0),ch,E,v=6,bev=.03)
  cyl(.36,.95,(0,0,.05),(0,0,0),ch,E,bev=.1);cyl(.42,.26,(0,0,.62),(0,0,0),ch,E,v=6,bev=.03);cyl(.15,.5,(0,0,.95),(0,0,0),ch,E)
  for k in range(4):
    a=k*H+.5;cyl(.085,.62,(math.cos(a)*.36,math.sin(a)*.36,1.2),(0,H,a),ch,E)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=.155,location=(math.cos(a)*.7,math.sin(a)*.7,1.2),segments=32,ring_count=20);last(ch,E)
  cyl(.2,.24,(0,0,1.22),(0,0,0),ch,E,bev=.05)
  cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=.225;cu.bevel_resolution=12;cu.use_fill_caps=True
  P=[(0,0,-.05),(.7,0,.0)]+[(1.05+.62*math.sin(t),0,-.62+.62*math.cos(t)) for t in [i*H/14 for i in range(15)]]+[(1.67,0,-1.05)]
  sp=cu.splines.new('POLY');sp.points.add(len(P)-1);sp.use_smooth=True
  for i,p in enumerate(P):sp.points[i].co=(*p,1)
  o=bpy.data.objects.new('c',cu);bpy.context.collection.objects.link(o);cu.materials.append(ch);o.parent=E
  cyl(.275,.22,(1.67,0,-1.02),(0,0,0),ch,E,bev=.03);cyl(.19,.02,(1.67,0,-1.135),(0,0,0),dk,E)
  # drop
  n,m=24,32;v=[];f=[]
  for i in range(n+1):
    t=math.pi*i/n;r=.17*math.sin(t)*math.sin(t/2)**1.6
    for j in range(m):v.append((1.67+r*math.cos(j*2*math.pi/m),r*math.sin(j*2*math.pi/m),-1.75+.27*math.cos(t)))
  for i in range(n):
    for j in range(m):f.append((i*m+j,i*m+(j+1)%m,(i+1)*m+(j+1)%m,(i+1)*m+j))
  obj('d',v,f,ch,par=E,smooth=True)
  light((-3,-4,5),380,1.6);light((4,-3,1),240,.4,4);light((0,-5,-3),60,3,.4);light((0,3,4),160,3,.6)
  cam(s,(0,-9.5,1.4),(-.1,0,-.2),66,1400,1200);go(s,'faucet')
def button(n,rot):
  s=reset();wl(.4);E=empty(rot);m=mat(.75,1,.2);dk=mat(.03,.3,.4)
  bpy.ops.mesh.primitive_uv_sphere_add(radius=1.5,location=(0,0,-1.1),segments=96,ring_count=64);o=last(m,E)
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,1.13),plane_no=(0,0,1),clear_inner=True);bm.to_mesh(o.data);bm.free()
  tor(.97,.075,(0,0,.02),(0,0,0),m,E);cyl(.97,.1,(0,0,-.03),(0,0,0),m,E,bev=.03)
  c=bpy.data.curves.new('t','FONT');c.body=' ';c.font=bpy.data.fonts.load('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc');c.size=.95;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.05;c.materials.append(dk)
  o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);o.location=(0,0,.37);o.parent=E
  cyl(.2,.2,(0,0,-.14),(0,0,0),m,E,bev=.03);tor(.24,.06,(0,0,-.4),(H,0,0),m,E)
  light((-4,-1,5),330,3);light((3,4,4),200,.5,3);light((0,-5,2),70,3,.5);cam(s,(0,-4,7),(0,0,0),80,600,600);go(s,n)
def roll():
  from PIL import Image,ImageDraw
  im=Image.new('L',(900,900),240);d=ImageDraw.Draw(im);rr=random.Random(2)
  for k in range(26):
    r=445-k*12;d.arc([450-r,450-r+rr.randint(-2,2),450+r,450+r],rr.randint(0,360),rr.randint(360,680),fill=90,width=3)
  im.save(T+'ring.png')
  s=reset();E=empty((0,0,-34));pp=mat(.85,0,.95);dk=mat(.05,0,.9);R=1.15;r0=.42;w=1.15
  cyl(R,2*w,(0,0,R),(H,0,0),pp,E)
  n=96
  for sg in (-1,):
    v=[(x,y,z) for q in (r0,R) for x,y,z in [(q*math.cos(i*2*math.pi/n),sg*(w+.004),R+q*math.sin(i*2*math.pi/n)) for i in range(n)]]
    obj('e',v,[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],mat(img='ring.png',rough=.95),uv=[(.5+x/2/R,.5+(z-R)/2/R) for x,y,z in v],par=E)
  cyl(r0,.01,(0,-w-.002,R),(H,0,0),dk,E);tor(r0,.035,(0,-w,R),(H,0,0),mat(.4,0,.9),E)
  # tail leaves the top-left of roll, falls, and runs along the floor to the right
  P=[]
  for i in range(41):a=H*1.0-i*(H*1.9)/40;P.append(((R+.02+.004*i)*math.cos(a),R+(R+.02+.004*i)*math.sin(a)))
  x,z=P[-1];K=120
  for i in range(1,K+1):
    t=i/K;P.append((x+t*4.9,max(.02,.02+z*(1-t*6)**2*(t<1/6)+.10*math.sin(t*15)**2*(1-t*.3)+(.9*max(0,t-.86)**1.3*3))))
  M=24;v=[];f=[]
  for i,(x,z) in enumerate(P):
    for j in range(M+1):
      y=-w+2*w*j/M;v.append((x,y+.25*max(0,(i-60)/100)**2,z+(.03*noise.noise(Vector((x*1.6,y*1.6,1))) if i>44 else 0)))
  for i in range(len(P)-1):
    for j in range(M):f.append((i*(M+1)+j,(i+1)*(M+1)+j,(i+1)*(M+1)+j+1,i*(M+1)+j+1))
  obj('tail',v,f,pp,par=E,smooth=True)
  for xx in (2.3,3.9):
    for j in range(26):box((.02,.05,.012),(xx,-w+2*w*(j+.5)/26+.02,.17 if xx<3 else .14),dk,E)
  light((-3,-1,6),420,1.2);light((-4,-5,1),50,1)
  cam(s,(0,-9.5,5),(1.35,0,.55),58,1700,1100);go(s,'roll')
def lamp():
  from PIL import Image,ImageDraw
  im=Image.new('L',(1200,600),190);d=ImageDraw.Draw(im)
  for x in range(0,1200,40):
    for y in range(0,600,40):d.ellipse([x+8,y+8,x+32,y+32],fill=0)
  im.save(T+'gz.png')
  s=reset();E=empty((0,0,12));br=mat(.7,1,.2);dk=mat(.04,.5,.35)
  cyl(.95,.2,(0,0,.1),(0,0,0),br,E,bev=.05);cyl(.86,.62,(0,0,.5),(0,0,0),br,E,bev=.04);cyl(.93,.12,(0,0,.86),(0,0,0),br,E,bev=.04)
  for z in (.3,.72):tor(.87,.03,(0,0,z),(0,0,0),dk,E)
  cyl(.62,1.1,(0,0,1.47),(0,0,0),mat(.012,0,.05),E)
  for k in range(6):a=k*math.pi/3+.25;cyl(.05,1.15,(.78*math.cos(a),.78*math.sin(a),1.47),(0,0,0),br,E)
  cyl(.93,.12,(0,0,2.08),(0,0,0),br,E,bev=.04)
  n=96;v=[(.6*math.cos(i*2*math.pi/n),.6*math.sin(i*2*math.pi/n),z) for z in (2.1,3.35) for i in range(n+1)]
  obj('g',v,[(i,i+1,n+2+i,n+1+i) for i in range(n)],mat(img='gz.png',rough=.6),uv=[((i%(n+1))/n*1.5,i//(n+1)*1.0) for i in range(2*n+2)],par=E,smooth=True)
  for k in range(4):a=k*H+.5;cyl(.04,1.3,(.74*math.cos(a),.74*math.sin(a),2.72),(0,0,0),br,E)
  cyl(.88,.1,(0,0,3.4),(0,0,0),br,E,bev=.03)
  bpy.ops.mesh.primitive_cone_add(radius1=.82,radius2=.2,depth=.32,location=(0,0,3.6),vertices=96);last(br,E)
  cyl(.14,.2,(0,0,3.82),(0,0,0),br,E,bev=.03);tor(.4,.05,(0,0,4.3),(H,0,0),br,E)
  # flame drawn in front of the dark glass
  fl=bpy.data.materials.new('f');fl.use_nodes=True;nt=fl.node_tree;nt.nodes.clear();e=nt.nodes.new('ShaderNodeEmission');e.inputs[1].default_value=1.5;ou=nt.nodes.new('ShaderNodeOutputMaterial');nt.links.new(e.outputs[0],ou.inputs[0])
  F=[(.13*math.sin(t)*(1-math.cos(t))*.9,-.66,1.62+.36*math.cos(t)) for t in [i*2*math.pi/40 for i in range(40)]]
  F=[(x,y,z) for x,y,z in F];obj('fl',F,[tuple(range(40))],fl)
  light((-3,-4,5),420,1.6,tgt=(0,0,2));light((4,-2,2),260,.4,5,tgt=(0,0,2));light((0,0,8),120,2)
  cam(s,(0,-11,4.2),(0,0,2.3),62,900,1500);go(s,'lamp')
def stick():
  s=reset();E=empty((0,0,-20));bd=mat(.035,0,.35);ch=mat(.75,1,.15);bl=mat(.03,0,.08);wh=mat(.8,0,.25);tp=mat(.045,0,.5)
  box((5.4,3,.75),(0,0,0),bd,E,bev=.12);box((5.1,2.7,.04),(0,0,.385),mat(.28,0,.6),E,bev=.02)
  for x in(-2.4,2.4):
    for y in(-1.2,1.2):cyl(.08,.04,(x,y,.42),(0,0,0),ch,E)
  cyl(.62,.06,(-1.5,0,.43),(0,0,0),ch,E,bev=.03);cyl(.5,.05,(-1.5,0,.475),(0,0,0),bl,E,bev=.02);cyl(.135,1.25,(-1.36,0,1.08),(0,.22,0),mat(.05,0,.3),E);cyl(.2,.16,(-1.47,0,.6),(0,.22,0),bl,E,bev=.04)
  bpy.ops.mesh.primitive_uv_sphere_add(radius=.47,location=(-1.16,0,1.92),segments=64,ring_count=40);last(bl,E)
  for i,(x,y) in enumerate([(.25,-.5),(1.1,-.15),(1.95,-.15),(.25,.4),(1.1,.75),(1.95,.75)]):
    m=wh if i in(0,2,4) else bl
    cyl(.36,.12,(x,y,.45),(0,0,0),bl if m is wh else ch,E,bev=.04);cyl(.27,.2,(x,y,.5),(0,0,0),m,E,bev=.07)
  light((-3,-3,6),400,1.5);light((2,-6,1.2),150,3,.5);light((4,-4,3),160,.5,3);light((0,4,4),260,4,.6)
  cam(s,(0,-8.6,5.6),(0,0,.45),58,1500,1200);go(s,'stick')
def coinb(n,rot):
  s=reset();wl(.5);E=empty(rot);m=mat(.75,1,.22);dk=mat(.01,.0,.5)
  cyl(1,.15,(0,0,0),(0,0,0),m,E,v=128,bev=.025);tor(.92,.04,(0,0,.075),(0,0,0),m,E)
  for i in range(90):
    a=i*math.pi/45;box((.03,.012,.12),(1.0*math.cos(a),1.0*math.sin(a),0),dk,E,(0,0,a))
  fn=bpy.data.fonts.load('/usr/share/fonts/opentype/noto/NotoSansCJK-Black.ttc')
  for txt,sz,y in [('100',1.18,.0)]:
    c=bpy.data.curves.new('t','FONT');c.body=txt;c.font=fn;c.size=sz;c.align_x='CENTER';c.align_y='CENTER';c.extrude=.012;c.materials.append(dk)
    o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o);o.location=(0,y,.085);o.parent=E
  light((-4,-1,5),420,4);light((3,4,4),200,1,3);light((0,-5,3),120,3,1);cam(s,(0,-4,7),(0,0,0),80,700,700);go(s,n)

def yen(n,img,rot,spin=0):
  s=reset();wl(.35);E=empty(rot);N=160
  m=mat(.6,1,.3);nt=m.node_tree;b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED')
  t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+img);t.image.colorspace_settings.name='Non-Color'
  bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.055
  nt.links.new(t.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
  r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(.07,.07,.07,1);r.color_ramp.elements[1].position=.8;r.color_ramp.elements[1].color=(.95,.95,.95,1)
  nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
  c_,s_=math.cos(spin),math.sin(spin);v=[(0,0,.066)]+[(math.cos(i*2*math.pi/N),math.sin(i*2*math.pi/N),.066) for i in range(N)]
  uv=[(.5+(x*c_-y*s_)/2,.5+(x*s_+y*c_)/2) for x,y,_ in v]
  obj('f',v,[(0,1+i,1+(i+1)%N) for i in range(N)],m,uv=uv,par=E)
  cyl(1.0,.13,(0,0,0),(0,0,0),mat(.03,.3,.5),E,v=160)
  light((-4,-1,5),420,4);light((3,4,4),220,1,3);light((0,-5,3),90,3,1);cam(s,(0,-4,7),(0,0,0),80,1000,1000);go(s,n)

def ubtn(n,rot):
  s=reset();wl(.3);E=empty(rot);N,K=96,24
  m=mat(.6,1,.3);nt=m.node_tree;b=next(x for x in nt.nodes if x.type=='BSDF_PRINCIPLED')
  t=nt.nodes.new('ShaderNodeTexImage');t.image=bpy.data.images.load(T+'btn.png');t.image.colorspace_settings.name='Non-Color'
  bp=nt.nodes.new('ShaderNodeBump');bp.inputs['Strength'].default_value=1;bp.inputs['Distance'].default_value=.06
  nt.links.new(t.outputs[0],bp.inputs['Height']);nt.links.new(bp.outputs[0],b.inputs['Normal'])
  r=nt.nodes.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.3;r.color_ramp.elements[0].color=(.16,.16,.16,1);r.color_ramp.elements[1].position=.8;r.color_ramp.elements[1].color=(.95,.95,.95,1)
  nt.links.new(t.outputs[0],r.inputs[0]);nt.links.new(r.outputs[0],b.inputs['Base Color'])
  v=[];f=[]
  for k in range(K+1):
    q=max(k/K,.001);z=.34*math.sqrt(max(0,1-(q*.97)**2))
    for i in range(N):a=i*2*math.pi/N;v.append((q*math.cos(a),q*math.sin(a),z))
  for k in range(K):
    for i in range(N):j=(i+1)%N;f.append((k*N+i,(k+1)*N+i,(k+1)*N+j,k*N+j))
  obj('f',v,f,m,uv=[(.5+x/2,.5+y/2) for x,y,_ in v],par=E,smooth=True)
  g=mat(.6,1,.25);cyl(1.0,.12,(0,0,.02),(0,0,0),g,E,v=128,bev=.03);cyl(.2,.2,(0,0,-.1),(0,0,0),g,E,bev=.03);tor(.25,.065,(0,0,-.36),(H,0,0),g,E)
  light((-4,-1,5),420,3);light((3,4,4),220,1,3);light((0,-5,2),90,3,1);cam(s,(0,-4,7),(0,0,0),80,900,900);go(s,n)

def rollh():
  s=reset();wl(.06);E=empty((0,0,30));R=1.0;w=1.6;n=128
  pp=mat(.88,0,.95);dk=mat(.05,0,.9)
  cyl(R,2*w,(0,0,0),(0,H,0),pp,E,v=128)
  v=[(-w-.004,q*math.cos(i*2*math.pi/n),q*math.sin(i*2*math.pi/n)) for q in (.36,R) for i in range(n)]
  obj('e',v,[(i,n+i,n+(i+1)%n,(i+1)%n) for i in range(n)],mat(img='ring.png',rough=.95),uv=[(.5+y/2/R,.5+z/2/R) for x,y,z in v],par=E)
  cyl(.36,.012,(-w-.003,0,0),(0,H,0),dk,E);tor(.36,.03,(-w,0,0),(0,H,0),mat(.4,0,.9),E)
  P=[(-(R+.02)*math.cos(a),(R+.02)*math.sin(a)) for a in [H*(1-i/30) for i in range(31)]]+[(-R-.02,-i*.07) for i in range(1,40)]
  v=[(sg*w,y,z) for y,z in P for sg in (-1,1)]
  obj('s',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(P)-1)],pp,par=E,smooth=True)
  light((-3,-8,-2.2),900,1.2);cam(s,(0,-10,2.2),(0,0,-.35),50,1500,1500)
  s.camera.data.type='ORTHO';s.camera.data.ortho_scale=4.7;go(s,'rollh')

def ike_pen():
  s=reset();wl(.3);E=empty((0,0,-28));bk=mat(.03,0,.12);gd=mat(.5,.5,.3);st=mat(.45,.5,.3)
  cyl(.16,2.6,(0,0,0),(0,H,0),bk,E,v=64,bev=.03)
  bpy.ops.mesh.primitive_uv_sphere_add(radius=.16,location=(-1.3,0,0),segments=48,ring_count=24);last(bk,E)
  for x in(-.25,-.38):cyl(.165,.05,(x,0,0),(0,H,0),gd,E,v=64)
  box((1.1,.06,.04),(-.85,0,.2),gd,E,bev=.015);bpy.ops.mesh.primitive_uv_sphere_add(radius=.06,location=(-.3,0,.2));last(gd,E)
  bpy.ops.mesh.primitive_cone_add(radius1=.13,radius2=.09,depth=.45,location=(1.52,0,0),rotation=(0,H,0),vertices=48);last(bk,E)
  # nib
  v=[(1.72,-.12,0),(1.72,.12,0),(2.35,0,0),(1.72,-.12,.035),(1.72,.12,.035),(2.35,0,.02)]
  obj('n',v,[(0,1,2),(3,5,4),(0,3,4,1),(1,4,5,2),(2,5,3,0)],gd,par=E)
  box((.5,.012,.06),(2.05,0,.03),bk,E);cyl(.025,.07,(1.85,0,.03),(0,0,0),bk,E)
  # paper knife below
  K=empty((0,0,-16));K.location=(0,-.9,-.08);K.parent=E
  v=[(-.3,-.17,0),(2.6,-.07,0),(3.2,0,0),(2.6,.07,0),(-.3,.17,0)];vv=v+[(x,y,.04*(1-abs(y)/.18)) for x,y,_ in v]
  obj('b',[(x,y,0) for x,y,_ in v]+[(x,y,.045 if abs(y)<.1 else .01) for x,y,_ in v],[(0,1,2,3,4),(9,8,7,6,5)]+[(i,(i+1)%5,5+(i+1)%5,5+i) for i in range(5)],st,par=K)
  box((.12,.6,.1),(-.35,0,.02),gd,K,bev=.03);cyl(.12,1.6,(-1.2,0,.02),(0,H,0),mat(.06,0,.35),K,v=48,bev=.03)
  bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(-2.05,0,.02),segments=48,ring_count=24);last(gd,K)
  light((-3,-3,6),420,1.6);light((4,-3,2),220,.5,4);light((0,4,4),180,3,.6)
  cam(s,(0,-3.6,10.5),(.1,-.45,0),48,1700,1150);go(s,'ike_pen')
def ike_ring():
  s=reset();wl(.3);E=empty((58,0,24));g=mat(.72,1,.2)
  bpy.ops.mesh.primitive_torus_add(major_radius=.62,minor_radius=.13,major_segments=128,minor_segments=32);o=last(g,E);o.scale=(1,1,1.5)
  for k in range(3):tor(.62,.012,(0,0,(k-1)*.08),(0,0,0),mat(.05,0,.4),E) if k==1 else None
  light((-3,-3,5),380,1.2);light((3,-2,1),200,.4,3);light((0,4,3),160,2,.5)
  cam(s,(0,-4,3.4),(0,0,0),70,900,900);go(s,'ike_ring')
def ike_glass():
  s=reset();wl(.3);E=empty((-14,0,8));m=mat(.04,.3,.25);gl=mat(.85,0,.05)
  for sg in(-1,1):
    tor(.55,.045,(sg*.68,0,0),(H,0,0),m,E)
    n=64;v=[(sg*.68+.53*math.cos(i*2*math.pi/n),0,.53*math.sin(i*2*math.pi/n)) for i in range(n)]
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=.035;sp=cu.splines.new('POLY')
    P=[(sg*1.2,0,.15),(sg*1.3,.5,.12),(sg*1.3,1.7,.1),(sg*1.25,2.1,-.25)];sp.points.add(3)
    for i,p in enumerate(P):sp.points[i].co=(*p,1)
    o=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(o);cu.materials.append(m);o.parent=E
  cu=bpy.data.curves.new('b','CURVE');cu.dimensions='3D';cu.bevel_depth=.035;sp=cu.splines.new('POLY');P=[(-.15,0,.32)]+[(.15*math.cos(math.pi-i*math.pi/8),0,.32+.14*math.sin(i*math.pi/8)) for i in range(9)];sp.points.add(len(P)-1)
  for i,p in enumerate(P):sp.points[i].co=(*p,1)
  o=bpy.data.objects.new('b',cu);bpy.context.collection.objects.link(o);cu.materials.append(m);o.parent=E
  light((-3,-4,4),420,1.4);light((3,-3,1),180,.5,3);light((0,3,4),200,3,.6)
  cam(s,(0,-4.2,3.6),(0,.55,-.1),58,1300,1000);go(s,'ike_glass')
def ike_perf():
  s=reset();wl(.25);E=empty((0,0,-18));gl=mat(.12,0,.06);gd=mat(.72,1,.15)
  box((1.6,.8,2.0),(0,0,1.0),gl,E,bev=.12)
  n=4;v=[(-.62,-.405,.35),(.62,-.405,.35),(.62,-.405,1.65),(-.62,-.405,1.65)]
  obj('lb',v,[(0,1,2,3)],mat(img='label.png',rough=.8),uv=[(0,0),(1,0),(1,1),(0,1)],par=E)
  cyl(.2,.2,(0,0,2.1),(0,0,0),gd,E,bev=.02);box((.95,.95,.85),(0,0,2.62),gd,E,bev=.06)
  light((-3,-4,5),420,1.4);light((4,-2,2),260,.4,4);light((0,4,3),200,3,.5)
  cam(s,(0,-7,3.2),(0,0,1.45),58,900,1250);go(s,'ike_perf')

def az_watch():
  s=reset();wl(.3);E=empty((0,0,-18));cs=mat(.72,1,.2);dk=mat(.03,0,.3);fc=mat(img='face.png',rough=.7)
  cyl(1.0,.28,(0,0,0),(0,0,0),cs,E,v=128,bev=.08);tor(.97,.05,(0,0,.15),(0,0,0),cs,E)
  n=128;v=[(0,0,.16)]+[(.93*math.cos(i*2*math.pi/n),.93*math.sin(i*2*math.pi/n),.16) for i in range(n)]
  obj('f',v,[(0,1+i,1+(i+1)%n) for i in range(n)],fc,uv=[(.5+x/1.86,.5+y/1.86) for x,y,_ in v],par=E)
  for a,L,w in((242.5,.5,.07),(30,.76,.045)):
    a=math.radians(a);box((w,L*1.2,.02),(math.sin(a)*L*.42,math.cos(a)*L*.42,.18),dk,E,(0,0,-a))
  cyl(.06,.05,(0,0,.19),(0,0,0),dk,E)
  cyl(.13,.22,(0,1.08,0),(H,0,0),cs,E,bev=.03);cyl(.17,.1,(0,1.22,0),(H,0,0),cs,E,bev=.03)
  o=tor(.28,.05,(0,1.55,0),(0,0,0),cs,E);o.scale=(1,1.15,1)
  P=[(0,1.85)]+[(.25+1.3*math.sin(t*2.6),1.85+1.6*t+.35*math.sin(t*7)) for t in [i/60 for i in range(1,61)]]
  P=[(x*.9-0.2*t,y) for t,(x,y) in enumerate(P)]
  for i in range(len(P)-1):
    (x,y),(x2,y2)=P[i],P[i+1];a=math.atan2(y2-y,x2-x)
    o=tor(.085,.022,((x+x2)/2,(y+y2)/2,.02),(H if i%2 else 0,0,a),cs,E);o.scale=(1.5,1,1)
  light((-4,-1,5),420,3);light((3,4,4),220,1,3);light((0,-5,3),90,3,1)
  cam(s,(0,-3.5,9),(0,1.1,0),55,1100,1500);go(s,'az_watch')
def az_ms():
  s=reset();wl(.3);E=empty((0,0,-9));nx,ny=40,55;W,Hh=1.6,2.2;v=[];uv=[];f=[]
  for j in range(ny+1):
    for i in range(nx+1):
      x=(i/nx-.5)*W;y=(j/ny-.5)*Hh
      z=.07*abs(y)/(Hh/2)+.03*abs(x)/(W/2)+.18*max(0,(x/(W/2))+(y/(Hh/2))-1.3)**2
      v.append((x,y,z));uv.append((i/nx,j/ny))
  for j in range(ny):
    for i in range(nx):a=j*(nx+1)+i;f.append((a,a+1,a+nx+2,a+nx+1))
  obj('m',v,f,mat(img='ms.png',rough=.9),uv=uv,par=E,smooth=True)
  light((-3,-3,6),480,2);light((3,2,3),120,2)
  cam(s,(0,-1.6,6.5),(0,0,0),50,1200,1500);go(s,'az_ms')
J=dict(az_watch=az_watch,az_ms=az_ms,ike_pen=ike_pen,ike_ring=ike_ring,ike_glass=ike_glass,ike_perf=ike_perf,rollh=rollh,u1=lambda:ubtn('u1',(20,-10,12)),u2=lambda:ubtn('u2',(46,34,-18)),u3=lambda:ubtn('u3',(152,24,10)),y1=lambda:yen('y1','yenB.png',(22,-8,10)),y2=lambda:yen('y2','yenA.png',(16,14,-12)),y3=lambda:yen('y3','yenB.png',(-12,38,-24)),clock=clock,t1=lambda:ticket('t1','t1.png',(-8,14,0),.12),t2=lambda:ticket('t2','t2.png',(12,-18,0),.05),whistle=whistle,cig=cig,book=book,pencil=pencil,faucet=faucet,roll=roll,lamp=lamp,stick=stick,bt1=lambda:button('bt1',(6,-10,-12)),bt2=lambda:button('bt2',(48,38,20)),bt3=lambda:button('bt3',(150,25,0)),cb1=lambda:coinb('cb1',(14,-10,12)),cb2=lambda:coinb('cb2',(-12,38,-20)),cb3=lambda:coinb('cb3',(50,-32,25)),coin1=lambda:coin('coin1',(10,-12,20)),coin2=lambda:coin('coin2',(-24,22,-30)))
for a in sys.argv[1:] or J:J[a]()
