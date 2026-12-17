from lib import *
a=sys.argv;W=int(a[1]);SP=int(a[2]);reset()
glowB=mat('glowB','#2f9dff',0,.4,0,5);glowG=mat('glowG','#86e62e',0,.4,0,5);disc=mat('disc','#0a1d52',.5,.22,1);pad=mat('pad','#1b2a4d',.4,.4)
Z='Z';P=math.pi
# platform
cyl(1.82,-.2,-.03,disc,None,.03,Z,n=128);cyl(1.7,-.05,0,mat('top','#12244f',.45,.3,.6),None,.01,Z,n=128);cyl(1.835,-.135,-.11,glowB,None,0,Z,n=128)
for i in range(24):
    t=i*P/12;cyl(.028,0,.012,steel(),None,.004,Z,(1.58*math.cos(t),1.58*math.sin(t),0),12)
def ring(r0,r1,z,m,loc=(0,0,0)):
    n=96;o=circ(r1,n);q=circ(r0,n);me=bpy.data.meshes.new('r');me.from_pydata([(x,y,z) for x,y in o+q],[],[[i,(i+1)%n,(i+1)%n+n,i+n] for i in range(n)]);ob=bpy.data.objects.new('r',me);ob.location=loc;return fin(ob,m)
ring(.66,.685,.004,glowB)
PA=[(-1.2,-.35),(1.12,-.62)]
for i,(x,y) in enumerate(PA):
    prism(rrect(.78,.78,.1),0,.05,pad,None,.012,Z,(x,y,0));
    prism(rrect(.70,.70,.08),.05,.054,glowG if i else glowB,None,0,Z,(x,y,0));prism(rrect(.67,.67,.07),.05,.058,dark(),None,0,Z,(x,y,0))
# arm
cyl(.52,0,.07,steel(),None,.015,Z);[cyl(.032,.07,.1,dark(),None,.006,Z,(.45*math.cos(i*P/4+.2),.45*math.sin(i*P/4+.2),0),6) for i in range(8)]
cyl(.43,.07,.24,white(),None,.04,Z);cyl(.4,.24,.275,dark(),None,.005,Z)
J1=empty('J1',(0,0,0))
cyl(.41,.275,.46,white(),J1,.04,Z);cyl(.415,.33,.36,navy(),J1,.004,Z)
for s in(-1,1):
    y0,y1=(.15,.27) if s>0 else(-.27,-.15)
    prism([(-.27,.4),(.27,.4),(.24,.75)]+[(.24*math.cos(t*P/20),.75+.24*math.sin(t*P/20)) for t in range(1,20)]+[(-.24,.75)],y0,y1,white(),J1,.025)
    f=-.3 if s<0 else .27;cyl(.19,f,f+.03,navy(),J1,.008,loc=(0,0,.75));cyl(.1,(-.325 if s<0 else .3),(-.3 if s<0 else .325),steel(),J1,.008,loc=(0,0,.75))
prism(rrect(.34,.3,.06,cx=-.36,cy=.5),-.16,.16,navy(),J1,.02)
J2=empty('J2',(0,0,.75),J1);L1,L2=1.25,1.08
prism(capsule(.215,.17,L1),-.12,.12,white(),J2,.035)
prism([(x*.62,.28+(z)*.66) for x,z in capsule(.2,.16,L1-.15)],-.128,.128,navy(),J2,.01)
text('INVARA',.185,mat('ink','#ffffff',0,.4),Matrix(((0,-1,0,0),(0,0,-1,-.13),(1,0,0,.62),(0,0,0,1))),J2)
J3=empty('J3',(0,0,L1),J2)
cyl(.2,-.16,.46,steel(),J3,.02);cyl(.215,-.2,-.13,navy(),J3,.015);cyl(.11,-.225,-.2,steel(),J3,.008);cyl(.215,.43,.5,navy(),J3,.015)
for i in range(6):cyl(.014,-.212,-.2,dark(),J3,.003,loc=(.16*math.cos(i*P/3),0,.16*math.sin(i*P/3)),n=6)
prism(capsule(.19,.115,L2),.14,.36,white(),J3,.035);prism([(x*.6,.3+z*.55) for x,z in capsule(.17,.11,L2-.1)],.132,.368,green(),J3,.01)
J5=empty('J5',(0,0,L2),J3)
cyl(.125,-.12,.4,steel(),J5,.015);cyl(.135,-.15,-.08,navy(),J5,.012);cyl(.135,.37,.43,navy(),J5,.012);cyl(.06,-.165,-.15,steel(),J5,.005)
cyl(.1,.1,.24,white(),J5,.015,Z);cyl(.115,.24,.275,steel(),J5,.006,Z);ring(.1,.118,.0,glowG).parent=J5;cyl(.118,.255,.262,glowG,J5,0,Z)
prism(rrect(.56,.17,.04),.275,.35,dark(),J5,.015,Z)
for n,s in(('F1',-1),('F2',1)):
    F=empty(n,(s*.235,0,.35),J5);prism([(-.035*s,0),(.035*s,0),(.035*s,.17),(.02*s,.2),(-.02*s,.2),(-.035*s,.1)],-.06,.06,steel(),F,.008);prism(rrect(.02,.07,.005,cx=-.03*s,cy=.16),-.055,.055,dark(),F,.003)
tube([(-.2,.17,.1),(-.3,.2,.55),(-.24,.24,1.05),(-.17,.3,1.28)],.022,dark(),J2)
tube([(-.16,.25,.1),(-.22,.25,.5),(-.15,.25,.95)],.02,dark(),J3)
# module
MO=empty('MOD',(0,0,0))
prism(rrect(.42,.42,.05),0,.085,mat('chip','#0c2f94',.4,.25,1),MO,.014,Z);prism(rrect(.3,.3,.035),.085,.1,mat('chip2','#0a1638',.5,.25,1),MO,.006,Z)
text('AI',.17,mat('glowW','#d9f1ff',0,.4,0,3),Matrix.Translation((0,0,.104)),MO,.004)
for k in range(4):
    for i in range(7):
        t=-.15+i*.05;p=[(t,-.222),(.222,t),(t,.222),(-.222,t)][k];prism(rrect(*((.022,.05) if k%2==0 else(.05,.022)),.004,2),.012,.03,gold(),MO,0,Z,(p[0],p[1],0))
# merge per parent+material
from collections import defaultdict
g=defaultdict(list)
bpy.context.view_layer.update()
for o in list(bpy.data.objects):
    if o.type=='MESH':g[(o.parent.name if o.parent else'',o.data.materials[0].name)].append(o)
for (pn,mn),os in g.items():
    for o in bpy.context.view_layer.objects:o.select_set(False)
    for o in os:
        o.data=o.data.copy() if o.data.users>1 else o.data;o.select_set(True)
    bpy.context.view_layer.objects.active=os[0]
    if len(os)>1:bpy.ops.object.join()
    os[0].name=(pn or'base')+'_'+mn
bpy.ops.export_scene.gltf(filepath='/home/claude/r/arm.glb',export_format='GLB',export_yup=True,export_texcoords=False,export_cameras=False,export_lights=False,export_animations=False)
# pose for still
def ik(x,y,h):
    r=math.hypot(x,y);d=math.hypot(r,h-.75);B=math.acos((L1*L1+d*d-L2*L2)/(2*L1*d));a1=math.atan2(r,h-.75)-B;a2=P-math.acos((L1*L1+L2*L2-d*d)/(2*L1*L2))
    J1.rotation_euler.z=math.atan2(y,x);J2.rotation_euler.y=a1;J3.rotation_euler.y=a2;J5.rotation_euler.y=P-a1-a2
def dup(loc):
    e=empty('m',loc)
    for c in MO.children:
        q=c.copy();bpy.context.collection.objects.link(q);q.parent=e;q.matrix_parent_inverse=Matrix()
    return e
ik(1.12,-.62,.98)
h=.98-.35-.2+.02;e=dup((1.12,-.62,h));e.rotation_euler.z=J1.rotation_euler.z
MO.location=(-1.2,-.35,.058);dup((-1.2,-.35,.158))
area((-4,-4,6),(0,0,1),3,700);area((4.5,-2,3.5),(0,0,1),2,350,'#cfe3ff');area((1,4.5,4),(0,0,1.2),3,700,'#6fb0ff');area((-4,3,1.5),(0,0,1),2,300,'#a6f06a')
shoot('/home/claude/r/arm.png',W,W,(1.1,-6.6,2.35),(0,0,.95),31.5,SP,True)
