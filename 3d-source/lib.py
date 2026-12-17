import bpy,math,sys
from mathutils import Vector,Matrix
FONT=None
def lin(h):
    h=h.lstrip('#');v=[int(h[i:i+2],16)/255 for i in(0,2,4)]
    return [c/12.92 if c<=.04045 else((c+.055)/1.055)**2.4 for c in v]+[1]
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    global FONT,M;M={}
    import glob
    c=[f for p in('**/Montserrat*Bold.ttf','**/Inter*Bold*','**/LiberationSans-Bold.ttf','**/DejaVuSans-Bold.ttf') for f in glob.glob('/usr/share/fonts/'+p,recursive=True)]
    FONT=bpy.data.fonts.load(c[0]) if c else None
M={}
def mat(n,col,metal=0,rough=.4,coat=0,emit=0,trans=0):
    if n in M:return M[n]
    m=bpy.data.materials.new(n);m.use_nodes=True;b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED');I=b.inputs
    I['Base Color'].default_value=lin(col);I['Metallic'].default_value=metal;I['Roughness'].default_value=rough
    I['Coat Weight'].default_value=coat;I['Coat Roughness'].default_value=.06
    if emit:I['Emission Color'].default_value=lin(col);I['Emission Strength'].default_value=emit
    if trans:I['Transmission Weight'].default_value=trans;I['IOR'].default_value=1.45
    M[n]=m;return m
def white():return mat('white','#e9edf3',0,.32,1)
def navy():return mat('navy','#0b2c86',.35,.3,1)
def blue():return mat('blue','#0f6be0',.3,.28,1)
def green():return mat('green','#6cc21c',.15,.3,1)
def steel():return mat('steel','#c3cad3',1,.24)
def dark():return mat('dark','#12161f',.2,.45)
def gold():return mat('gold','#e2b45c',1,.25)
def fin(o,m,par=None,bev=0,seg=3):
    bpy.context.collection.objects.link(o) if o.name not in bpy.context.collection.objects else 0
    o.data.materials.clear();o.data.materials.append(m)
    if bev:
        b=o.modifiers.new('b','BEVEL');b.width=bev;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.6
        dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
    if o.type=='MESH':
        for p in o.data.polygons:p.use_smooth=True
        o.data.set_sharp_from_angle(angle=.6)
    if par:o.parent=par
    return o
def prism(pts,y0,y1,m,par=None,bev=.02,axis='Y',loc=(0,0,0)):
    """outline in (x,z) extruded along Y, or (x,y) along Z"""
    n=len(pts);f=(lambda p,t:(p[0],t,p[1])) if axis=='Y' else (lambda p,t:(p[0],p[1],t))
    v=[f(p,y0) for p in pts]+[f(p,y1) for p in pts]
    fs=[list(range(n)),list(range(2*n-1,n-1,-1))]+[[i,i+n,(i+1)%n+n,(i+1)%n] for i in range(n)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],fs);me.update()
    import bmesh;b=bmesh.new();b.from_mesh(me);bmesh.ops.recalc_face_normals(b,faces=b.faces);b.to_mesh(me);b.free()
    o=bpy.data.objects.new('p',me);o.location=loc;return fin(o,m,par,bev)
def circ(r,n=56,cx=0,cy=0):return[(cx+r*math.cos(2*math.pi*i/n),cy+r*math.sin(2*math.pi*i/n)) for i in range(n)]
def cyl(r,a,b,m,par=None,bev=.015,axis='Y',loc=(0,0,0),n=56):return prism(circ(r,n),a,b,m,par,bev,axis,loc)
def rrect(w,h,r,n=8,cx=0,cy=0):
    o=[]
    for k,(sx,sy) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
        for i in range(n+1):
            a=math.pi/2*(k+i/n);o.append((cx+sx*(w/2-r)+r*math.cos(a),cy+sy*(h/2-r)+r*math.sin(a)))
    return o
def capsule(r1,r2,L,n=24):
    s=math.asin((r1-r2)/L);o=[]
    for i in range(n+1):a=s+(math.pi-2*s)*i/n;o.append((r2*math.cos(a),L+r2*math.sin(a)))
    for i in range(n+1):a=math.pi-s+(math.pi+2*s)*i/n;o.append((r1*math.cos(a),r1*math.sin(a)))
    return o
def empty(n,loc,par=None):
    o=bpy.data.objects.new(n,None);bpy.context.collection.objects.link(o);o.location=loc
    if par:o.parent=par
    return o
def text(s,size,m,mw,par=None,ex=.006):
    c=bpy.data.curves.new('t','FONT');c.body=s;c.size=size;c.extrude=ex;c.align_x='CENTER';c.align_y='CENTER';c.resolution_u=4
    if FONT:c.font=FONT
    o=bpy.data.objects.new('t',c);bpy.context.collection.objects.link(o)
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    o=bpy.data.objects.new('text',me);bpy.context.collection.objects.link(o);me.materials.clear();me.materials.append(m)
    if par:o.parent=par
    o.matrix_local=mw;return o
def tube(pts,r,m,par=None):
    c=bpy.data.curves.new('c','CURVE');c.dimensions='3D';c.bevel_depth=r;c.bevel_resolution=3;c.resolution_u=10
    s=c.splines.new('BEZIER');s.bezier_points.add(len(pts)-1)
    for b,p in zip(s.bezier_points,pts):b.co=p;b.handle_left_type=b.handle_right_type='AUTO'
    o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o)
    me=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()));bpy.data.objects.remove(o)
    return fin(bpy.data.objects.new('tube',me),m,par)
def area(loc,tgt,size,power,col='#ffffff'):
    l=bpy.data.lights.new('a','AREA');l.size=size;l.energy=power;l.color=lin(col)[:3];o=bpy.data.objects.new('a',l);bpy.context.collection.objects.link(o)
    o.location=loc;o.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
def shoot(path,w,h,cam,tgt,fov,samples,transparent=False,world='#8ea2c8',ws=.35,exp=0):
    s=bpy.context.scene;c=bpy.data.cameras.new('c');c.sensor_fit='VERTICAL';c.angle=math.radians(fov);o=bpy.data.objects.new('c',c);bpy.context.collection.objects.link(o)
    o.location=cam;o.rotation_euler=(Vector(tgt)-Vector(cam)).to_track_quat('-Z','Y').to_euler();s.camera=o
    wd=bpy.data.worlds.new('w');wd.use_nodes=True;b=wd.node_tree.nodes['Background'] if 'Background' in wd.node_tree.nodes else wd.node_tree.nodes.new('ShaderNodeBackground');b.inputs[0].default_value=lin(world);b.inputs[1].default_value=ws;s.world=wd
    s.render.engine='CYCLES';s.cycles.samples=samples;s.cycles.use_denoising=True;s.cycles.max_bounces=8;s.render.film_transparent=transparent
    s.render.resolution_x=w;s.render.resolution_y=h;s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast';s.view_settings.exposure=exp
    s.render.filepath=path;bpy.ops.render.render(write_still=True)
