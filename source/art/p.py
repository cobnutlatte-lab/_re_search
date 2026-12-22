from kit import *
import kit
from bpy_extras.object_utils import world_to_camera_view as wv
def M(c,met=0,ro=.5,img=None,em=0):
  m=mat(.5,met,ro,img);b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED')
  if not img:b.inputs['Base Color'].default_value=(*[(int(c[i:i+2],16)/255)**2.2 for i in(1,3,5)],1)
  if em and img:
    t=next(x for x in m.node_tree.nodes if x.type=='TEX_IMAGE');m.node_tree.links.new(t.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=em
  return m
def quad(p,m,E=None,uv=((0,0),(1,0),(1,1),(0,1))):return obj('q',p,[(0,1,2,3)],m,uv=uv,par=E)
def rbox(w,h,d,r,m,E,z=0):
  P=[];
  for cx,cy,a0 in((w/2-r,h/2-r,0),(-w/2+r,h/2-r,90),(-w/2+r,-h/2+r,180),(w/2-r,-h/2+r,270)):
    for k in range(13):a=math.radians(a0+k*7.5);P.append((cx+r*math.cos(a),cy+r*math.sin(a)))
  n=len(P);o=obj('r',[(x,y,z) for x,y in P]+[(x,y,z+d) for x,y in P],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)],m,par=E)
  b=o.modifiers.new('b','BEVEL');b.width=min(d*.3,.03);b.segments=3;b.limit_method='ANGLE';return o
def lights(k=1):light((-4,-3,6),420*k,2.2);light((4,-2,4),170*k,2);light((0,5,4),160*k,3,.7)
def watch():
  s=reset();wl(.5);E=empty((0,0,-24));le=M('#4a2a18',0,.55);ed=M('#c9b48a',0,.8);cs=M('#b9c0c2',1,.25);dk=M('#15191b',0,.3)
  for sg in(1,-1):
    v=[];f=[];n=40;L=3.0 if sg>0 else 2.5
    for i in range(n+1):
      t=i/n;y=sg*(.82+t*L);w=.42-.12*t;z=-.02+.16*math.sin(t*3.1)
      if i==n:w*=.6
      v+=[(-w,y,z),(w,y,z),(-w,y,z+.09),(w,y,z+.09)]
    for i in range(n):
      a=i*4;b=a+4;f+=[(a+2,a+3,b+3,b+2),(a,b,b+1,a+1),(a,a+2,b+2,b),(a+1,b+1,b+3,a+3)]
    f+=[(n*4,n*4+2,n*4+3,n*4+1)];obj('st',v,f,le,par=E)
    for i in range(1,24):
      t=i/25;y=sg*(.82+t*L);w=.36-.12*t;z=.075+.16*math.sin(t*3.1)
      for q in(-1,1):box((.022,.07,.012),(q*w,y,z),ed,E)
    if sg>0:
      for i in range(5):t=.5+i*.09;cyl(.045,.02,(0,.82+t*L,.075+.16*math.sin(t*3.1)),(0,0,0),dk,E,v=24)
  y=-3.36;box((.9,.07,.09),(0,y,.06),cs,E,bev=.03);box((.9,.07,.09),(0,y+.42,.06),cs,E,bev=.03)
  for q in(-1,1):box((.07,.45,.09),(q*.42,y+.2,.06),cs,E,bev=.03)
  cyl(1.0,.3,(0,0,.06),(0,0,0),cs,E,v=128,bev=.09);tor(.94,.055,(0,0,.22),(0,0,0),cs,E);cyl(.13,.2,(1.08,0,.07),(0,H,0),cs,E,v=32,bev=.02)
  for a in(-1,1):
    for b in(-1,1):box((.13,.36,.2),(a*.47,b*.93,.03),cs,E,bev=.05)
  n=96;obj('f',[(0,0,.225)]+[(.9*math.cos(i*2*math.pi/n),.9*math.sin(i*2*math.pi/n),.225) for i in range(n)],[(0,1+i,1+(i+1)%n) for i in range(n)],M('',0,.5,'wface.png'),uv=[(.5,.5)]+[(.5+.48*math.cos(i*2*math.pi/n),.5+.48*math.sin(i*2*math.pi/n)) for i in range(n)],par=E)
  for a,L,w in((70.5,.46,.07),(126,.72,.045),(212,.78,.015)):
    a=math.radians(a);box((w,L,.015),(math.sin(a)*L*.44,math.cos(a)*L*.44,.25+w*.1),dk if w>.02 else M('#a3241b'),E,(0,0,-a))
  cyl(.05,.05,(0,0,.26),(0,0,0),cs,E,v=32);lights();cam(s,(0,-3.6,11.5),(0,.05,0),58,760,900);go(s,'watch')
def glasses():
  s=reset();wl(.6);E=empty((0,0,14));m=M('#3a2418',0,.22);g=M('#cfd8d6',0,.08);b=next(x for x in g.node_tree.nodes if x.type=='BSDF_PRINCIPLED');b.inputs['Alpha'].default_value=.3;hg=M('#c9b27a',1,.25)
  def tube(P,r,mm):
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=r;cu.bevel_resolution=6;sp=cu.splines.new('POLY');sp.points.add(len(P)-1)
    for i,p in enumerate(P):sp.points[i].co=(*p,1)
    o=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(o);cu.materials.append(mm);o.parent=E;return o
  for sg in(-1,1):
    Q=[]
    for i in range(65):a=i*2*math.pi/64;Q.append((sg*.8+.66*abs(math.cos(a))**.8*math.copysign(1,math.cos(a)),0,.6+.54*abs(math.sin(a))**.8*math.copysign(1,math.sin(a))))
    tube(Q,.075,m);obj('g',Q[:-1],[tuple(range(64))],g,par=E);box((.14,.1,.2),(sg*1.5,.05,.85),m,E,bev=.04);box((.05,.03,.08),(sg*1.5,-.01,.85),hg,E,bev=.01)
    e=-sg*.15 if sg>0 else .5;tube([(sg*1.5,.08,.85)]+[(sg*1.5+(-sg*2.3)*t,.18+.14*(sg>0)+.05*t,.85-.02*t-(.0 if t<.72 else (t-.72)**2*7)) for t in[i/30 for i in range(31)]],.055,m)
  tube([(-.16+.32*t,0,.78+.1*math.sin(t*math.pi)) for t in[i/12 for i in range(13)]],.07,m)
  E.rotation_euler=(math.radians(-68),0,math.radians(12));lights();cam(s,(0,-4.6,6.5),(0,.35,0),62,900,620);go(s,'glasses')
def scarf():
  s=reset();wl(.35);n=170;v=[];uv=[];f=[]
  for j in range(n+1):
    for i in range(n+1):
      x=i/n*4-2;y=j/n*4-2;p=Vector((x*.8,y*.8,1.3));w=Vector((noise.noise(p),noise.noise(p+Vector((5,2,1))),0))
      r=1-abs(noise.noise(Vector((x*.75+w.x*1.1,y*.42+w.y*1.1,7))))*2;q=1-abs(noise.noise(Vector((x*.6-y*1.1+w.x,y*.6+x*.5,3))))*2
      z=.17*max(r,0)**3+.13*max(q,0)**3+.05*noise.noise(p*2.2)+.25*max(0,-y-.6)**2*.3
      v.append((x*(.8+.05*w.x)+.35*w.x,y*.72+.35*w.y,z));uv.append((i/n,j/n))
  for j in range(n):
    for i in range(n):
      x=i/n*2-1;y=j/n*2-1
      if abs(x)+max(0,-y)*.95<1.02-.0*y and y<.72:a=j*(n+1)+i;f.append((a,a+1,a+n+2,a+n+1))
  o=obj('c',v,f,M('',0,.95,'cloth.png'),uv=uv,smooth=True);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.03
  light((-5,1.5,1.7),620,1);light((3,-4,5),120,3);cam(s,(0,-3.8,6.4),(0,-.1,0),60,900,760);go(s,'scarf')
def phone():
  s=reset();wl(.5);E=empty((0,0,-17));rbox(1.7,3.3,.18,.22,M('#1a1f21',.2,.25),E);quad([(-.76,-1.36,.185),(.76,-1.36,.185),(.76,1.3,.185),(-.76,1.3,.185)],M('',0,.15,'phone.png',.35),E);box((.3,.035,.01),(0,1.48,.185),M('#59666a',.5,.4),E);lights(.8);cam(s,(0,-3.4,8.4),(0,-.05,0),62,760,900);go(s,'phone')
def ledger(im,n):
  import types
  src=open('props_library.py').read();a=src.index('def book()');b=src.index('def pencil()');c=src[a:b].replace("'nba.png'","'la.png'").replace("'nbb.png'",f"'{im}'").replace("mat(.03,0,.3)","M('#4a1d18',0,.45)").replace("s,'book'",f"s,'{n}'").replace('1500,1150','1000,767')
  g=dict(globals());exec(c,g);g['book']()
def laptop():
  s=reset();wl(.6);E=empty((0,0,8));al=M('#aeb7ba',.7,.35);k=M('#20282b',0,.5)
  rbox(3.4,2.3,.11,.12,al,E)
  for r in range(5):
    for c in range(14):box((.185,.19,.03),(-1.38+c*.212,.78-r*.235,.12),k,E,bev=.01)
  box((1.1,.7,.008),(0,-.75,.112),M('#98a3a6',.6,.4),E)
  L=empty((104,0,0));L.parent=E;L.location=(0,1.13,.1);o=rbox(3.4,2.25,.07,.12,al,L,-.07);o.location=(0,1.13,0);quad([(-1.62,.1,.004),(1.62,.1,.004),(1.62,2.14,.004),(-1.62,2.14,.004)],M('',0,.2,'scr.png',.9),L)
  lights(.8);cam(s,(0,-7.2,5.2),(0,.55,.75),56,1000,820);go(s,'laptop')
def camera_():
  s=reset();wl(.3);E=empty((0,0,-24));bk=mat(.05,0,.5);ch=mat(.6,1,.25);box((2.6,.8,1.15),(0,0,.6),bk,E,bev=.08);box((2.6,.82,.3),(0,0,1.3),ch,E,bev=.06);box((.8,.8,.35),(0,0,1.6),ch,E,bev=.08);box((.5,.04,.2),(0,-.42,1.6),bk,E)
  cyl(.62,.5,(0,-.6,.65),(H,0,0),bk,E,bev=.03);cyl(.55,.3,(0,-.95,.65),(H,0,0),ch,E,bev=.03);cyl(.44,.05,(0,-1.1,.65),(H,0,0),mat(.02,.3,.05),E);tor(.5,.03,(0,-1.1,.65),(H,0,0),bk,E)
  for i in range(4):tor(.625,.012,(0,-.45-i*.1,.65),(H,0,0),ch,E)
  cyl(.2,.14,(-.95,0,1.52),(0,0,0),ch,E,bev=.02);cyl(.23,.16,(.85,0,1.52),(0,0,0),ch,E,bev=.02);cyl(.08,.12,(.5,0,1.5),(0,0,0),bk,E);lights();cam(s,(0,-6.5,3.4),(0,-.1,.8),60,800,680);go(s,'camera')
def bobbin():
  s=reset();wl(.3)
  for (x,y,a) in((0,0,-25),(1.3,1.0,35)):
    E=empty((0,0,a));E.location=(x,y,0);w=mat(.25,0,.5);t=mat(.85,0,.9);cyl(.16,3.3,(0,0,.6),(0,H,0),w,E,bev=.02);cyl(.6,.14,(-1.4,0,.6),(0,H,0),w,E,bev=.03);cyl(.6,.14,(1.4,0,.6),(0,H,0),w,E,bev=.03)
    for i in range(52):tor(.36+.1*math.sin(i/51*math.pi),.03,(-1.27+i*.05,0,.6),(0,H+(.05 if i%2 else -.05),0),t,E)
  lights();cam(s,(0,-6.2,4.6),(.55,.45,.5),58,850,720);go(s,'bobbin')
def stove():
  s=reset();wl(.25);E=empty((0,0,-16));w=mat(.75,0,.4);k=mat(.05,0,.5);c=mat(.6,1,.25);cyl(1.05,.7,(0,0,.4),(0,0,0),w,E,bev=.06);cyl(1.15,.08,(0,0,.06),(0,0,0),k,E);cyl(.62,1.4,(0,0,1.45),(0,0,0),mat(.3,.3,.4),E)
  for i in range(14):a=i*2*math.pi/14;cyl(.025,1.45,(.86*math.cos(a),.86*math.sin(a),1.45),(0,0,0),c,E,v=12)
  for z in(1.0,1.5,2.0):tor(.86,.025,(0,0,z),(0,0,0),c,E)
  cyl(.95,.14,(0,0,2.25),(0,0,0),k,E,bev=.04);cyl(.2,1.6,(0,0,3.0),(0,0,0),c,E,bev=.02);cyl(.2,1.7,(.7,0,3.75),(0,H,0),c,E,bev=.02);bpy.ops.mesh.primitive_uv_sphere_add(radius=.21,location=(0,0,3.75));last(c,E)
  cyl(.1,.08,(0,-1.05,.4),(H,0,0),k,E);lights();cam(s,(0,-9.5,4.2),(.25,0,1.9),60,760,900);go(s,'stove')
def helmet():
  s=reset();wl(.3);E=empty((-10,8,-28));m=mat(.7,0,.25);bpy.ops.mesh.primitive_uv_sphere_add(radius=1,segments=96,ring_count=48);o=last(m,E);o.scale=(1,1.18,.92)
  bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.bisect_plane(bm,geom=bm.verts[:]+bm.edges[:]+bm.faces[:],plane_co=(0,0,0),plane_no=(0,0,1),clear_inner=True);bm.to_mesh(o.data)
  so=o.modifiers.new('s','SOLIDIFY');so.thickness=.05
  t=tor(1.0,.045,(0,0,.02),(0,0,0),m,E);t.scale=(1,1.18,1);v=[];n=30
  for i in range(n+1):a=math.radians(200+140*i/n);b=math.sin((i/n)*math.pi)*.5;v+=[(math.cos(a),1.18*math.sin(a),.03),((1+b*.4)*math.cos(a),(1.18+b)*math.sin(a),-.1*b)]
  o=obj('v',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)],m,par=E,smooth=True);so=o.modifiers.new('s','SOLIDIFY');so.thickness=.05
  for x in(-.28,0,.28):
    P=[]
    for i in range(25):a=math.radians(-55+i*5.6);P.append((x,1.18*math.sin(a)*(1-x*x)**.5,.94*math.cos(a)*(1-x*x)**.5))
    cu=bpy.data.curves.new('t','CURVE');cu.dimensions='3D';cu.bevel_depth=.05;sp=cu.splines.new('POLY');sp.points.add(24)
    for i,p in enumerate(P):sp.points[i].co=(*p,1)
    q=bpy.data.objects.new('t',cu);bpy.context.collection.objects.link(q);cu.materials.append(m);q.parent=E
  lights();cam(s,(0,-6,2.7),(0,-.1,.35),62,800,640);go(s,'helmet')
rd=random.Random(4)
def man(x,y,z,h,c,l,hair=.03,sit=0,long=0,skin=.55):
  k=h/1.7;G=lambda v,ro:M(v,0,ro) if isinstance(v,str) else mat(v,0,ro);mc=G(c,.9);ml=G(l,.9);sk=G(skin,.6);mh=G(hair,.7);tw=rd.uniform(-.1,.1);E=empty((0,0,math.degrees(tw)));E.location=(x,y,z);E.scale=(k,k,k)
  def lim(a,b,r1,r2,m):
    a=Vector(a);b=Vector(b);d=b-a;bpy.ops.mesh.primitive_cone_add(radius1=r1,radius2=r2,depth=d.length,location=(a+b)/2,rotation=d.to_track_quat('Z','Y').to_euler(),vertices=20);last(m,E)
    for p in(a,b):bpy.ops.mesh.primitive_uv_sphere_add(radius=(r1 if p==a else r2)*1.0,location=p,segments=16,ring_count=8);last(m,E)
  b=.45 if sit else .85
  for q in(-1,1):
    if sit:lim((q*.1,0,b),(q*.13,-.42,b),.09,.07,ml);lim((q*.13,-.42,b),(q*.13,-.4,.05),.065,.045,ml)
    else:lim((q*.09,0,b),(q*.11,0,.06),.09,.055,ml)
    e=(q*.27,-.04,b+.24);lim((q*.2,0,b+.5),e,.06,.05,mc);lim(e,(q*(.12 if sit else rd.choice([.1,.27])),-.2 if sit else -.1,b+.03),.05,.035,mc)
  lim((0,0,b),(0,0,b+.42),.155,.17,mc)
  if not sit:lim((0,0,b-.16),(0,0,b+.12),.185,.15,mc);lim((-.14,0,b+.5),(.14,0,b+.5),.075,.075,mc);lim((0,0,b+.5),(0,0,b+.62),.05,.05,sk)
  bpy.ops.mesh.primitive_uv_sphere_add(radius=.115,location=(0,0,b+.73),segments=24,ring_count=16);o=last(sk,E);o.scale=(.86,.95,1.14)
  bpy.ops.mesh.primitive_uv_sphere_add(radius=.125,location=(0,.03,b+.765),segments=24,ring_count=16);o=last(mh,E);o.scale=(.95,1,1.08)
  if long:bpy.ops.mesh.primitive_uv_sphere_add(radius=.13,location=(0,.06,b+.66),segments=24,ring_count=16);o=last(mh,E);o.scale=(1.05,.8,1.3)
  for q in(-1,1):bpy.ops.mesh.primitive_uv_sphere_add(radius=.017,location=(q*.037,-.103,b+.745));last(mh,E)
  box((.05,.01,.012),(0,-.107,b+.675),mat(.2),E);return E
def group(on,n):
  global rd;rd=random.Random(4);s=reset();s.render.film_transparent=False;wl(.8);b=next(x for x in s.world.node_tree.nodes if x.type=='BACKGROUND');b.inputs[0].default_value=(.62,.78,.95,1)
  sea=M('#2f5f73',0,.2);sand=M('#cdb88e',0,1);T1=['#a8443a','#e8e2d2','#38507a','#6d7f4a','#d9a441','#8a5a78','#5b8f96'];B1=['#2a2f3d','#4a3b30','#6b6a62','#20242a'];H1=['#17120f','#2a1c14','#8d8a86']
  for m,yy0,yy1,z in((sand,-9,7,0),(sea,7,300,.02)):
    N=50;v=[(x*3-75,yy0+(yy1-yy0)*(j/N)**2,z+(.05*noise.noise(Vector((x*1.3,j*.7,0))) if m is sand else .1*noise.noise(Vector((x*2.1,j*1.1,3))))) for j in range(N+1) for x in range(N+1)];obj('p',v,[(j*(N+1)+i,j*(N+1)+i+1,(j+1)*(N+1)+i+1,(j+1)*(N+1)+i) for j in range(N) for i in range(N)],m,smooth=True)
  for i in range(7):man(-2.05+i*.66,.9+rd.uniform(-.1,.1),0,rd.uniform(1.6,1.78),T1[i],rd.choice(B1),H1[2] if i in(0,5) else rd.choice(H1[:2]),long=i%3==1,skin='#c99a78')
  for i in range(6):man(-1.72+i*.66,-.25+rd.uniform(-.06,.06),-.12,rd.uniform(1.6,1.72),T1[(i*3+2)%7],rd.choice(B1),rd.choice(H1[:2]),1,i%2,'#c99a78')
  p=None
  if on:man(2.72,1.0,0,1.88,'#12171b','#12171b','#0d0d0d',skin='#b9a596');p=Vector((2.72,.95,1.75))
  light((-6,-7,6),1300,1.2);cam(s,(.2,-7.2,1.75),(.2,0,.95),46,960,640);bpy.context.view_layer.update();go(s,n)
  if on:q=wv(s,s.camera,p);open('smear.txt','w').write(f'{q.x} {1-q.y}')
def stage():
  global rd;rd=random.Random(9);s=reset();s.render.film_transparent=False;wl(.12);box((12,3,.9),(0,2,.45),mat(.16,0,.6));
  N=160;obj('cu',[(x*.07-5.6,3.2+.12*math.sin(x*.9),z) for z in(0,6) for x in range(N+1)],[(i,i+1,N+2+i,N+1+i) for i in range(N)],mat(.12,0,.9),smooth=True)
  quad([(-3.1,3.0,3.1),(3.1,3.0,3.1),(3.1,3.0,4.03),(-3.1,3.0,4.03)],mat(img='banner.png',rough=.8))
  for i in range(6):x=-2.6+i*1.04;man(x,1.9,.9,1.6,rd.choice([.7,.4,.85,.15]),rd.choice([.1,.3]),rd.choice([.6,.8,.3]),1,i%2);box((.5,.5,.06),(x,2.0,1.29),mat(.05))
  for j in range(3):
    for i in range(9):
      x=-3.6+i*.9+(j%2)*.45+rd.uniform(-.1,.1);y=-1.2-j*1.1;z=.95+rd.uniform(-.06,.06);h=mat(rd.choice([.02,.4,.6,.03]),0,.8);bpy.ops.mesh.primitive_uv_sphere_add(radius=.17,location=(x,y,z+.1));o=last(h);o.scale=(.9,1,1.15);bpy.ops.mesh.primitive_uv_sphere_add(radius=.34,location=(x,y,z-.42));o=last(mat(rd.choice([.05,.15,.3]),0,.9));o.scale=(1,.6,1.1)
  light((-2,-3,6),380,1.5,tgt=(0,2,1.5));light((3,-2,6),260,1.5,tgt=(0,2,2.5));cam(s,(.4,-8.2,2.5),(0,1.5,2.0),44,960,640);go(s,'stage')
J=dict(watch=watch,glasses=glasses,scarf=scarf,phone=phone,l0=lambda:ledger('lb0.png','ledger0'),l1=lambda:ledger('lb1.png','ledger1'),laptop=laptop,camera=camera_,bobbin=bobbin,stove=stove,helmet=helmet,g0=lambda:group(0,'group0'),g1=lambda:group(1,'group1'),stage=stage)
for a in sys.argv[1:] or J:J[a]()
