from lib import *
which,W,SP=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);Z='Z'
def studio(col='#eef3fb'):
    reset()
    fl=mat('floor',col,0,.35)
    pts=[(-8,0)]+[(5+1.5*math.sin(a*math.pi/24),1.5-1.5*math.cos(a*math.pi/24)) for a in range(13)]+[(6.5,9)]
    v=[(x,y,z) for x in(-14,14) for y,z in pts];n=len(pts)
    me=bpy.data.meshes.new('f');me.from_pydata(v,[],[[i,i+1,i+1+n,i+n] for i in range(n-1)]);fin(bpy.data.objects.new('f',me),fl)
    area((-4,-3,6),(0,0,.5),3.5,620);area((5,-1,4),(0,0,.5),2.5,260,'#cfe0ff');area((0,-6,2),(0,0,.6),3,45)
def rot(objs,loc,r):
    e=empty('g',loc);e.rotation_euler=r
    for o in objs:
        if o.parent is None:o.parent=e
    return e
def new(f):
    b=set(bpy.data.objects);f();return[o for o in bpy.data.objects if o not in b]
def TX(x,y,z):return Matrix.Translation((x,y,z))
def consult():
    studio()
    prism(rrect(4.1,1.9,.2),0,.12,navy(),None,.04,Z)
    for i,(h,m) in enumerate([(.45,white()),(.75,steel()),(1.1,blue()),(1.6,green())]):prism(rrect(.56,.56,.09),.12,.12+h,m,None,.035,Z,(-1.45+i*.78,.25,0))
    pts=[(-1.45,.25,.95),(-.67,.25,1.28),(.11,.25,1.66),(.89,.25,2.16)]
    g=gold();tube(pts,.03,g)
    for p in pts:
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.085,location=p,segments=40,ring_count=20);fin(bpy.context.object,g)
    def mg():
        bpy.ops.mesh.primitive_torus_add(major_radius=.55,minor_radius=.06,major_segments=96,minor_segments=24);fin(bpy.context.object,steel())
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.53,segments=64,ring_count=32);o=bpy.context.object;o.scale=(1,1,.13);fin(o,mat('glass','#ffffff',0,.0,0,0,1))
        c=cyl(.05,.6,.78,steel(),None,.005,'Y');d=cyl(.085,.76,1.6,dark(),None,.04,'Y');e=cyl(.09,.76,.84,gold(),None,.01,'Y')
    rot(new(mg),(1.75,-.62,.78),(math.radians(62),math.radians(0),math.radians(205)))
    shoot(P,W,W*3//4,(-1.6,-6.4,2.7),(.35,0,.86),31,SP,world='#dfe8fa',ws=.7)
def soft():
    studio()
    sc=mat('screen','#0a1638',.2,.25,1)
    def win():
        prism(rrect(3.2,2.1,.14),-.06,.06,white(),None,.03);prism(rrect(3.02,1.7,.08,cy=-.12),-.085,-.05,sc,None,.01)
        for i,c in enumerate((green(),blue(),steel())):cyl(.055,-.1,-.05,c,None,.01,loc=(-1.38+i*.17,0,.88))
        cols=dict(b=mat('lb','#2f9dff',0,.3,0,1.6),g=mat('lg','#86e62e',0,.3,0,1.4),w=mat('lw','#dfe9ff',0,.3,0,.9))
        for r,row in enumerate(['b.5 w.8','_.2 g.4 w.5 b.3','_.2 w.7 g.35','_.4 b.45 w.5','_.2 g.55','b.3']):
            x=-1.36
            for t in row.split():
                w=float(t[1:]);
                if t[0]!='_':prism(rrect(w,.1,.05,cx=x+w/2,cy=.5-r*.23),-.125,-.08,cols[t[0]],None,.008)
                x+=w+.09
    rot(new(win),(-.25,.35,1.2),(math.radians(-8),0,math.radians(-14)))
    def ph():
        prism(rrect(.82,1.62,.13),-.05,.05,steel(),None,.02);prism(rrect(.76,1.56,.11),-.062,-.04,sc,None,.004)
        prism(rrect(.62,.5,.07,cy=.42),-.085,-.055,blue(),None,.01)
        for i in range(3):prism(rrect(.62,.17,.05,cy=-.02-i*.23),-.08,-.055,white(),None,.008)
        prism(rrect(.16,.16,.08,cx=-.18,cy=.42),-.11,-.08,green(),None,.01)
    rot(new(ph),(1.5,-.55,.83),(math.radians(-8),0,math.radians(12)))
    for x,y,s,m in((-1.75,-.75,.42,green()),(-1.2,-1.05,.28,blue())):
        o=prism(rrect(s,s,.07),0,s,m,None,.04,Z,(x,y,0));o.rotation_euler.z=.5
    shoot(P,W,W*3//4,(.9,-6.4,2.1),(.1,0,.9),32,SP,world='#dfe8fa',ws=.7)
def contract():
    studio()
    pap=mat('paper','#fbfcff',0,.6);inkm=mat('ink','#14224d',0,.6);ln=mat('line','#aab7d6',0,.6)
    def d():
        prism(rrect(2.5,3.2,.12),0,.07,navy(),None,.025,Z);prism(rrect(2.22,2.8,.02),.075,.095,pap,None,.004,Z,(0,-.1,0))
        prism(rrect(.95,.3,.08),.07,.19,steel(),None,.03,Z,(0,1.42,0));cyl(.17,.07,.24,steel(),None,.03,Z,(0,1.55,0))
        text('AGREEMENT',.2,inkm,TX(0,.92,.097),None,.002)
        for i,w in enumerate((1.75,1.75,1.5,1.75,1.1)):prism(rrect(w,.05,.02),.095,.099,ln,None,0,Z,(-.875+w/2,.6-i*.2,0))
        for s in(-.5,.5):prism(rrect(.78,.018,.008),.095,.099,inkm,None,0,Z,(s,-1.12,0))
        z=.102;tube([(-.8,-1.02,z),(-.68,-.8,z),(-.62,-1.06,z),(-.5,-.86,z),(-.42,-1.05,z),(-.28,-.92,z),(-.16,-1.0,z)],.011,mat('sig','#1250d8',0,.3))
        n=40;o=[((.27 if i%2 else .235)*math.cos(i*math.pi/20),(.27 if i%2 else .235)*math.sin(i*math.pi/20)) for i in range(n)]
        prism(o,.097,.14,green(),None,.01,Z,(.62,-.55,0));cyl(.17,.14,.155,mat('g2','#3d8d12',.1,.3,1),None,.006,Z,(.62,-.55,0))
        tube([(.54,-.55,.165),(.6,-.62,.165),(.72,-.47,.165)],.018,white())
    rot(new(d),(-.2,0,0),(0,0,math.radians(14)))
    def pen():
        cyl(.085,.42,1.35,navy(),None,.01,Z);cyl(.09,1.3,1.38,gold(),None,.01,Z);cyl(.095,1.38,2.15,navy(),None,.05,Z);cyl(.06,.2,.42,dark(),None,.01,Z)
        prism([(-.05,.22),(.05,.22),(.045,.12),(0,0),(-.045,.12)],-.012,.012,gold(),None,.004)
        prism(rrect(.035,.6,.015,cy=1.8),-.13,-.1,gold(),None,.008)
    rot(new(pen),(.98,-1.0,.14),(math.radians(-38),math.radians(40),0))
    shoot(P,W,W*3//4,(.3,-5.6,4.6),(.1,.02,.3),27,SP,world='#dfe8fa',ws=.7)
P=f'/home/claude/r/{which}.png';globals()[which]()
