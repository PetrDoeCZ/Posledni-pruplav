import bpy,bmesh,math,random
from mathutils import Vector
TILT=math.radians(25);PI=math.pi
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene;s.render.engine='CYCLES';s.cycles.device='CPU';s.render.threads_mode='AUTO'
    w=bpy.data.worlds.new('w');s.world=w;w.use_nodes=True
    bg=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground')
    out=next((n for n in w.node_tree.nodes if n.type=='OUTPUT_WORLD'),None) or w.node_tree.nodes.new('ShaderNodeOutputWorld')
    w.node_tree.links.new(bg.outputs[0],out.inputs[0]);bg.inputs[0].default_value=(.42,.6,.9,1);bg.inputs[1].default_value=.55
    l=bpy.data.lights.new('sun','SUN');l.energy=4.3;l.angle=.012;l.color=(1,.93,.82);o=bpy.data.objects.new('sun',l);s.collection.objects.link(o)
    d=Vector((-.75,-.32,.86)).normalized();o.rotation_euler=d.to_track_quat('Z','Y').to_euler()
    c=bpy.data.cameras.new('c');c.type='ORTHO';c.sensor_fit='HORIZONTAL';c.clip_end=5000;co=bpy.data.objects.new('c',c);s.collection.objects.link(co)
    co.location=(0,-math.sin(TILT)*1500,math.cos(TILT)*1500);co.rotation_euler=(TILT,0,0);s.camera=co
    s.render.pixel_aspect_x=1/math.cos(TILT);s.render.pixel_aspect_y=1;s.render.resolution_percentage=100
    s.view_settings.view_transform='AgX'
    try:s.view_settings.look='AgX - Medium High Contrast'
    except Exception as e:print(e)
    s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.use_persistent_data=True
    s.cycles.use_adaptive_sampling=True
    return s
def frame(s,w,h,units,spp,transparent=True):
    s.render.resolution_x=w;s.render.resolution_y=h;s.camera.data.ortho_scale=units;s.cycles.samples=spp;s.render.film_transparent=transparent
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
def catcher(s,size=2000):
    bpy.ops.mesh.primitive_plane_add(size=size);o=bpy.context.object;o.is_shadow_catcher=True;return o
_m={}
def mat(col,rough=.55,metal=0,var=.18,scale=.35,bump=.15,emit=0,streak=False,col2=None):
    k=(col,rough,metal,var,scale,bump,emit,streak,col2)
    if k in _m:
        try:_m[k].name;return _m[k]
        except ReferenceError:pass
    m=bpy.data.materials.new('m');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links.new
    p=next(n for n in N if n.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
    tc=N.new('ShaderNodeTexCoord');mp=N.new('ShaderNodeMapping');L(tc.outputs['Object'],mp.inputs[0])
    if streak:mp.inputs['Scale'].default_value=(1,1,.15)
    n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=scale;n.inputs['Detail'].default_value=8;n.inputs['Roughness'].default_value=.65;L(mp.outputs[0],n.inputs['Vector'])
    r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].position=.32;r.color_ramp.elements[1].position=.68
    c2=col2 or tuple(max(0,c*(1-var*2)) for c in col);r.color_ramp.elements[0].color=(*c2,1);r.color_ramp.elements[1].color=(*[min(1,c*(1+var*.6)) for c in col],1)
    L(n.outputs[0],r.inputs[0]);L(r.outputs[0],p.inputs['Base Color'])
    if bump:
        b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=bump;b.inputs['Distance'].default_value=.5;L(n.outputs[0],b.inputs['Height']);L(b.outputs[0],p.inputs['Normal'])
    if emit:
        p.inputs['Emission Color'].default_value=(*col,1);p.inputs['Emission Strength'].default_value=emit
    _m[k]=m;return m
class Model:
    def __init__(s,sc):s.sc=sc;s.root=bpy.data.objects.new('root',None);sc.collection.objects.link(s.root)
    def add(s,me,m,bevel=0,smooth=False,par=None):
        o=bpy.data.objects.new('o',me);s.sc.collection.objects.link(o);me.materials.clear();me.materials.append(m);o.parent=par or s.root
        if smooth:
            for p in me.polygons:p.use_smooth=True
        if bevel:
            b=o.modifiers.new('b','BEVEL');b.width=bevel;b.segments=2;b.limit_method='ANGLE'
        return o
    def box(s,x,y,z,sx,sy,sz,m,bevel=.25,taper=1,rot=0):
        "z = spodek; taper zužuje horní stranu"
        me=bpy.data.meshes.new('b');a,b=sx/2,sy/2
        v=[(-a,-b,0),(a,-b,0),(a,b,0),(-a,b,0)]+[(-a*taper,-b*taper,sz),(a*taper,-b*taper,sz),(a*taper,b*taper,sz),(-a*taper,b*taper,sz)]
        me.from_pydata(v,[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]);o=s.add(me,m,min(bevel,sx*.3,sy*.3,sz*.3));o.location=(x,y,z);o.rotation_euler.z=rot;return o
    def cyl(s,x,y,z,r,h,m,axis='z',r2=None,n=20,bevel=0):
        me=bpy.data.meshes.new('c');bm=bmesh.new();bmesh.ops.create_cone(bm,cap_ends=True,segments=n,radius1=r,radius2=r if r2 is None else r2,depth=h);bmesh.ops.translate(bm,verts=bm.verts,vec=(0,0,h/2));bm.to_mesh(me);bm.free()
        o=s.add(me,m,bevel);
        for p in me.polygons:p.use_smooth=len(p.vertices)==4
        o.location=(x,y,z)
        if axis=='x':o.rotation_euler=(0,PI/2,0)
        elif axis=='-x':o.rotation_euler=(0,-PI/2,0)
        elif axis=='y':o.rotation_euler=(-PI/2,0,0)
        elif not isinstance(axis,str):o.rotation_euler=Vector(axis).to_track_quat('Z','Y').to_euler()
        return o
    def ball(s,x,y,z,sx,sy,sz,m,sub=3):
        me=bpy.data.meshes.new('s');bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=sub,radius=1);bm.to_mesh(me);bm.free();o=s.add(me,m,smooth=True);o.location=(x,y,z);o.scale=(sx,sy,sz);return o
    def bar(s,a,b,r,m,n=6):
        d=Vector(b)-Vector(a);return s.cyl(*a,r,d.length,m,axis=tuple(d),n=n)
    def loft(s,secs,m,deck=None,boot=None):
        "secs: seznam (x, půlšířka paluby, výška paluby, půlšířka na hladině). Trup + paluba."
        v=[];f=[];mi=[]
        for x,wd,h,ww in secs:
            v+=[(x,-ww*.8,-3),(x,-ww,0),(x,-(ww*.82+wd*.18),.9),(x,-wd,h),(x,wd,h),(x,ww*.82+wd*.18,.9),(x,ww,0),(x,ww*.8,-3)]
        n=len(secs)
        for i in range(n-1):
            for j in range(7):
                a=i*8+j;f.append((a,a+8,a+9,a+1));mi.append(1 if j==3 else 2 if j in(1,5) else 0)
        f.append(tuple(range(8)));mi.append(0)
        me=bpy.data.meshes.new('h');me.from_pydata(v,[],f);o=s.add(me,m);me.materials.append(deck or m);me.materials.append(boot or m)
        for p,i in zip(me.polygons,mi):p.material_index=i
        bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free()
        return o
def hull(L,B,H,sheer=.35,bow=.42,stern=.8,flare=.78,n=44):
    S=[]
    for i in range(n+1):
        t=i/n;x=-L/2+L*t
        if t>1-bow:u=(t-1+bow)/bow;w=(1-u**2.1)**.92
        elif t<.2:u=t/.2;w=stern+(1-stern)*math.sin(u*PI/2)
        else:w=1
        u=max(0,(t-1+bow)/bow);h=H*(1+sheer*max(0,(t-.55)/.45)**2)
        ww=w*(1-(1-flare)*(.3+.7*u));S.append((x-(0 if t<.98 else 0),max(.12,B/2*w),h,max(.05,B/2*ww*(1 if u<.96 else .3))))
    return S
