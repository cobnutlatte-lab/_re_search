import json
src=open('p.py').read();exec(src[:src.index("J=dict(")])
from bpy_extras.object_utils import world_to_camera_view as wv
PT=len(sys.argv)>1 and sys.argv[1]=='p'
s=reset();s.render.film_transparent=False;s.cycles.samples=72;s.cycles.max_bounces=6
b=next(x for x in s.world.node_tree.nodes if x.type=='BACKGROUND');b.inputs[0].default_value=(.35,.55,.6,1);b.inputs[1].default_value=.045
OB={}
def grp(name,x,y,rz,sc=1):
  E=empty((0,0,rz));E.location=(x,y,0);E.scale=(sc,sc,sc);OB[name]=E;return E
def lt(loc,tgt,e,sx,sy,c):
  l=bpy.data.lights.new('l','AREA');l.energy=e;l.shape='RECTANGLE';l.size=sx;l.size_y=sy;l.color=c;o=bpy.data.objects.new('l',l);bpy.context.collection.objects.link(o);o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
WY=2.6;BW,BH,BZ=(4.9,5.9,4.5) if PT else (9.6,3.75,3.35)     # 보드 안쪽 크기와 중심 높이
wall=M('#3d5356',0,.85);box((40,.1,20),(0,WY+.12,4),wall)
cork=M('',0,.95,'cork.png');quad([(-BW/2,WY-.02,BZ-BH/2),(BW/2,WY-.02,BZ-BH/2),(BW/2,WY-.02,BZ+BH/2),(-BW/2,WY-.02,BZ+BH/2)],cork,uv=((0,0),(BW/2.2,0),(BW/2.2,BH/2.2),(0,BH/2.2)))
al=M('#9ba8a9',.7,.35)
for q in(-1,1):box((.13,.16,BH+.26),(q*(BW/2+.065),WY-.05,BZ),al,bev=.015);box((BW+.26,.16,.13),(0,WY-.05,BZ+q*(BH/2+.065)),al,bev=.015)
# 벽의 신문
def sheet(img,x,z,w,h,r):
  c,k=math.cos(math.radians(r)),math.sin(math.radians(r));P=[(-w/2,-h/2),(w/2,-h/2),(w/2,h/2),(-w/2,h/2)];quad([(x+a*c-d*k,WY-.03,z+a*k+d*c) for a,d in P],M('',0,.95,img))
if PT:sheet('n1.png',-3.55,4.6,1.3,1.75,2);sheet('n2.png',3.55,5.0,1.3,1.75,-2)
else:sheet('n1.png',-6.1,3.9,1.75,2.35,1.5);sheet('n2.png',6.15,4.1,1.75,2.35,-2);sheet('n0.png',6.3,1.8,1.6,2.1,1.2)
# 형광등
TZ=BZ+BH/2+(.55 if PT else .5);TL=BW*.62;box((TL+.5,.42,.16),(0,WY-.75,TZ+.17),M('#aab5b5',.3,.5),bev=.03)
tb=M('#f4ffff',0,.4);bb=next(x for x in tb.node_tree.nodes if x.type=='BSDF_PRINCIPLED');bb.inputs['Emission Color'].default_value=(.86,1,.98,1);bb.inputs['Emission Strength'].default_value=7
cyl(.055,TL,(0,WY-.75,TZ),(0,H,0),tb)
lt((0,WY-1.5,TZ+.1),(0,.6,0),250 if PT else 330,TL,.2,(.84,1,.97));lt((0,-7,7),(0,0,1),60,5,3,(.6,.8,.9))
# 책상
D0=-4.6 if PT else -2.5;top=M('#8b999b',.55,.42);box((26,WY-D0,.16),(0,(WY+D0)/2,-.08),top,bev=.03);box((26,.1,3),(0,D0+.12,-1.7),M('#26373a',.2,.6))
P=dict(box=(-1.8,1.1,14,.76),lap=(.5,.95,4,.68),radio=(2.45,1.75,-20,.0),papers=(-1.45,-1.25,8,.92),rep=(.95,-1.35,-7,.86),phone=(1.55,-3.05,-14,.78),memo=(-1.45,-3.1,12,.95)) if PT else dict(box=(-4.55,.75,13,1),papers=(-2.35,-.35,7,.95),lap=(.1,.55,-2,.95),rep=(2.45,-.55,-8,.9),phone=(4.7,-.75,-14,.9),radio=(3.75,1.7,-7,1),memo=(-.45,-1.35,10,.85))
if PT:P['radio']=(2.42,.75,-13,.64);P['phone']=(1.75,-2.95,-14,.76);P['memo']=(-1.35,-3.15,10,.98)
# 증거물 상자
E=grp('box',*P['box']);cb=M('#a98455',0,.9);ci=M('#7d5f3b',0,.95);W,L,T=2.2,1.6,1.25
for q in(-1,1):box((.05,L,T),(q*W/2,0,T/2),cb,E);box((W,.05,T),(0,q*L/2,T/2),cb,E)
box((W,L,.04),(0,0,.03),ci,E)
for q in(-1,1):box((.7,L,.035),(q*(W/2+.3),0,T-.12),cb,E,(0,q*.5,0))
box((W,.5,.035),(0,L/2+.2,T+.12),cb,E,(.6,0,0));quad([(-.78,-L/2-.03,.3),(.78,-L/2-.03,.3),(.78,-L/2-.03,1.0),(-.78,-L/2-.03,1.0)],M('',0,.8,'label2.png'),E)
rt=M('#b72d24',0,.4);pl=M('#dfe8e8',0,.15)
for i,(x,r) in enumerate(((-.65,-7),(-.2,4),(.3,-3),(.72,8))):box((.62,.05,1.15),(x,-.2+i*.2,T*.62+.32),pl,E,(math.radians(-10),math.radians(r),0),bev=.01);a=math.radians(r);box((.62,.06,.14),(x+math.sin(a)*.5,-.2+i*.2+.09,T*.62+.32+.5),rt,E,(math.radians(-10),a,0))
# 서류 무더기
E=grp('papers',*P['papers']);rr=random.Random(2);z=.02
for i in range(26):
  f=i in(0,1,8,9,17,18);w,h=(1.72,2.2) if f else(1.55,2.05);t=.022 if f else rr.choice([.012,.03,.045]);a=math.radians(rr.uniform(-6,6))
  box((w,h,t),(rr.uniform(-.07,.07),rr.uniform(-.07,.07),z+t/2),M('#c39b62',0,.85) if f else M(rr.choice(['#eeece2','#e3dfd0','#f5f4ee','#d5cfbb']),0,.9),E,(0,0,a));z+=t+.004
E2=empty((0,0,-5));E2.parent=E;E2.location=(.02,0,z);quad([(-.77,-1.02,.012),(.77,-1.02,.012),(.77,1.02,.012),(-.77,1.02,.012)],M('',0,.9,'form.png'),E2)
E3=empty((0,0,19));E3.parent=E;E3.location=(.28,-.2,z+.02);quad([(-.72,-.95,.012),(.72,-.95,.012),(.72,.95,.05),(-.72,.95,.012)],M('',0,.95,'n0.png'),E3)
# 노트북
E=grp('lap',*P['lap']);al2=M('#aeb7ba',.6,.35);k=M('#20282b',0,.5);rbox(3.0,2.0,.11,.12,al2,E)
for r in range(5):
  for c in range(14):box((.16,.16,.03),(-1.2+c*.185,.68-r*.205,.12),k,E,bev=.01)
box((1,.6,.008),(0,-.66,.112),M('#98a3a6',.6,.4),E)
Lx=empty((103,0,0));Lx.parent=E;Lx.location=(0,1.0,.1);o=rbox(3.0,1.95,.07,.12,al2,Lx,-.07);o.location=(0,.98,0);quad([(-1.42,.09,.004),(1.42,.09,.004),(1.42,1.86,.004),(-1.42,1.86,.004)],M('',0,.2,'scr.png',.85),Lx)
# 클립보드 감정서
E=grp('rep',*P['rep']);box((1.95,2.6,.06),(0,0,.04),M('#5b4030',0,.6),E,bev=.03);quad([(-.86,-1.2,.09),(.86,-1.2,.09),(.86,1.12,.09),(-.86,1.12,.09)],M('',0,.9,'report.png'),E);box((.85,.22,.09),(0,1.17,.13),al,E,bev=.03);cyl(.1,.5,(0,1.27,.17),(0,H,0),al,E)
q=empty((0,0,63));q.parent=E;q.location=(.72,-.55,.16);bk=M('#15191c',0,.2);gd=M('#c2a25c',1,.3);cyl(.065,1.3,(0,0,0),(0,H,0),bk,q,v=32);cyl(.069,.05,(.1,0,0),(0,H,0),gd,q,v=32);bpy.ops.mesh.primitive_cone_add(radius1=.055,radius2=.01,depth=.3,location=(.78,0,0),rotation=(0,H,0));last(gd,q)
# 전화기
E=grp('phone',*P['phone']);bd=M('#22292b',0,.4);kk=M('#8d9998',0,.5)
o=obj('ph',[(-.85,-.95,0),(.85,-.95,0),(.85,.95,0),(-.85,.95,0),(-.8,-.9,.16),(.8,-.9,.16),(.8,.9,.5),(-.8,.9,.5)],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],bd,par=E);m=o.modifiers.new('b','BEVEL');m.width=.06;m.segments=4
for r in range(4):
  for c in range(3):y=-.62+(3-r)*.25;box((.17,.16,.06),(.12+c*.23,y,.2+(y+.9)*.189),kk,E,(math.radians(10.7),0,0),bev=.02)
box((.66,.26,.03),(.35,.62,.47),M('#9fb39a',0,.3),E,(math.radians(10.7),0,0));
# 수화기: 본체 윗면과 같은 기울기의 좌표계에서 만든다 (y는 앞에서 뒤로, z는 윗면에서 위로)
TA=math.atan2(.34,1.8);Q=empty((math.degrees(TA),0,0));Q.parent=E;Q.location=(-.47,-.9,.165);hs=M('#2c3537',0,.28);dk=M('#101516',0,.6);LN=1.83
box((.62,LN*.98,.03),(0,LN/2,.012),dk,Q,bev=.01)                       # 거치대 홈
for y in(.3,LN-.3):cyl(.25,.1,(0,y,.06),(0,0,0),bd,Q,bev=.03)            # 받침
V=[];F=[];n=48;m=28
for i in range(n+1):
  u=i/n*2-1;e=max(0,(abs(u)-.52)/.48);e=e*e*(3-2*e)                     # 0 손잡이, 1 양끝
  cap=(1-max(0,(abs(u)-.9)/.1)**2)**.5 if abs(u)>.9 else 1
  y=LN/2+u*(LN/2-.02);wx=(.125+.125*e)*max(cap,.05);hz=(.082+.018*e)*max(cap,.05);zc=.44-.15*e-.02*u*u
  for k in range(m):
    a=k*2*math.pi/m;c,q=math.cos(a),math.sin(a);V.append((wx*math.copysign(abs(c)**.72,c),y,zc+hz*math.copysign(abs(q)**.72,q)))
F=[(i*m+k,i*m+(k+1)%m,(i+1)*m+(k+1)%m,(i+1)*m+k) for i in range(n) for k in range(m)]+[tuple(range(m))[::-1],tuple(range(n*m,n*m+m))]
obj('hs',V,F,hs,par=Q,smooth=True)
for y in(.3,LN-.3):cyl(.235,.17,(0,y,.2),(0,0,0),hs,Q,bev=.035)          # 아래를 보는 송수화부
# 꼬인 줄: 수화기 앞쪽 끝에서 나와 책상에 늘어졌다가 본체 왼쪽 뒤로 들어간다
import numpy as np
K=np.array([(-.47,-.93,.36),(-.47,-1.12,.2),(-.72,-1.32,.075),(-1.12,-1.12,.075),(-1.3,-.6,.075),(-1.16,-.05,.075),(-1.22,.35,.075),(-.98,.6,.09),(-.84,.6,.14)],float);t=np.linspace(0,1,len(K));N=1500
def cr(x):
  f=min(x*(len(K)-1),len(K)-1.0001);i=int(f);f-=i;p=[K[max(0,min(len(K)-1,i+d))] for d in(-1,0,1,2)];return .5*((2*p[1])+(p[2]-p[0])*f+(2*p[0]-5*p[1]+4*p[2]-p[3])*f*f+(3*p[1]-p[0]-3*p[2]+p[3])*f**3)
C=[Vector(cr(i/N)) for i in range(N+1)];cu=bpy.data.curves.new('c','CURVE');cu.dimensions='3D';cu.bevel_depth=.017;cu.bevel_resolution=3;sp=cu.splines.new('POLY');sp.points.add(N)
for i in range(N+1):
  T=(C[min(N,i+1)]-C[max(0,i-1)]).normalized();A=T.cross(Vector((0,0,1)));A=A.normalized() if A.length>.05 else Vector((1,0,0));B=T.cross(A);w=min(1,i/60,(N-i)/60);a=i/N*2*math.pi*62;sp.points[i].co=(*(C[i]+(A*math.cos(a)+B*math.sin(a))*.052*w),1)
o=bpy.data.objects.new('c',cu);bpy.context.collection.objects.link(o);cu.materials.append(hs);o.parent=E
# 라디오 시계
E=grp('radio',*P['radio']);box((2.0,.7,.85),(0,0,.45),M('#2a3133',0,.45),E,bev=.07);quad([(-.1,-.36,.32),(.85,-.36,.32),(.85,-.36,.7),(-.1,-.36,.7)],M('',0,.2,'led.png',2.2),E)
for i in range(9):box((.62,.03,.022),(-.55,-.36,.2+i*.062),M('#0b0e0f'),E)
for x in(.1,.4,.7):cyl(.055,.06,(x,-.38,.18),(H,0,0),al,E,v=24)
# 수첩
E=grp('memo',*P['memo']);box((1.1,1.42,.09),(0,0,.05),M('#20353a',0,.6),E,bev=.02);quad([(-.49,-.65,.1),(.49,-.65,.1),(.49,.62,.1),(-.49,.62,.1)],M('',0,.9,'memo.png'),E)
for i in range(9):tor(.05,.012,(-.44+i*.11,.66,.09),(0,H,0),al,E)
# 정면 카메라 (세로선이 기울지 않게 shift만 쓴다)
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(co);s.camera=co
if PT:co.location=(0,-13.5,4.6);c.lens=47;c.sensor_fit='VERTICAL';c.sensor_height=36;c.shift_y=-.125;s.render.resolution_x,s.render.resolution_y=900,1500
else:co.location=(0,-11.5,4.7);c.lens=34;c.shift_y=-.183;s.render.resolution_x,s.render.resolution_y=1920,1080
co.rotation_euler=(H,0,0);bpy.context.view_layer.update()
def rect(ps):q=[wv(s,co,Vector(p)) for p in ps];x=[v.x*100 for v in q];y=[(1-v.y)*100 for v in q];return [round(v,2) for v in(min(x),min(y),max(x)-min(x),max(y)-min(y))]
def kids(o):
  for ch in o.children:yield ch;yield from kids(ch)
J={'board':rect([(-BW/2,WY-.02,BZ-BH/2),(BW/2,WY-.02,BZ+BH/2)])}
for n,E in OB.items():J[n]=rect([o.matrix_world@Vector(c) for o in kids(E) if o.type in('MESH','CURVE') for c in o.bound_box])
json.dump(J,open('hot_p.json' if PT else 'hot_l.json','w'));print(J)
if '-z' in sys.argv:
  h=J['phone'];s.render.use_border=True;s.render.use_crop_to_border=True;s.render.border_min_x=max(0,h[0]/100-.06);s.render.border_max_x=min(1,(h[0]+h[2])/100+.02);s.render.border_min_y=max(0,1-(h[1]+h[3])/100-.02);s.render.border_max_y=min(1,1-h[1]/100+.03);s.cycles.samples=40;s.render.resolution_percentage=130;go(s,'zoom_p' if PT else 'zoom_l');sys.exit()
if '-q' in sys.argv:s.render.resolution_percentage=45;s.cycles.samples=16
go(s,'room_p' if PT else 'room_l')
