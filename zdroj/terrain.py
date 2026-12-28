import sys,json,time;from flora import *;import ships
from scipy.ndimage import gaussian_filter,map_coordinates
RW=int(sys.argv[1]);SPP=int(sys.argv[2]);out=sys.argv[3]
s=reset();rng=np.random.default_rng(4);P=json.load(open('path.json'));px,py,hw=[np.array(P[k])for k in('px','py','hw')]
ST=2;X0,X1,Y0,Y1=-60,1340,-80,800;xs=np.arange(X0,X1+1,ST);ys=np.arange(Y0,Y1+1,ST);nx,ny=len(xs),len(ys)
XX,YY=np.meshgrid(xs,ys);D=np.full(XX.shape,1e9)
for i in range(0,len(px),2):D=np.minimum(D,np.hypot(XX-px[i],YY-py[i])-hw[i])
def fbm(sc,seed,o=5):
    r=np.random.default_rng(seed);z=np.zeros(XX.shape);a=1
    for k in range(o):
        g=gaussian_filter(r.normal(size=XX.shape),sc/ST/2**k,mode='wrap');z+=a*g/g.std();a*=.55
    return z/z.std()
n1,n2,n3=fbm(90,1),fbm(26,2),fbm(9,3)
ED=D+n3*1.6+n2*1.5   # nepravidelný břeh jen pro povrch
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
Z=np.where(D<0,-15*(1-np.exp(D/20)),0)+sm(-1,12,ED)*2.6+sm(8,90,D)*(3+n1*2.2)+sm(4,20,D)*n2*.7+n3*.18
rock=sm(.95,1.5,n2+n1*.35)*sm(10,24,D);Z+=rock*(2.2+n3*1.1)
V=np.stack([XX,-YY,Z],-1).reshape(-1,3);idx=np.arange(nx*ny).reshape(ny,nx);F=np.stack([idx[:-1,:-1],idx[1:,:-1],idx[1:,1:],idx[:-1,1:]],-1).reshape(-1,4)
me=bpy.data.meshes.new('t');me.vertices.add(len(V));me.vertices.foreach_set('co',V.astype('f').ravel());me.loops.add(F.size);me.loops.foreach_set('vertex_index',F.astype('i').ravel());me.polygons.add(len(F));me.polygons.foreach_set('loop_start',np.arange(len(F),dtype='i')*4);me.update();me.polygons.foreach_set('use_smooth',np.ones(len(F),bool))
for n,v in(('d',ED),('rock',rock),('dry',n1*.5+n2*.35)):a=me.attributes.new(n,'FLOAT','POINT');a.data.foreach_set('value',v.astype('f').ravel())
o=bpy.data.objects.new('t',me);s.collection.objects.link(o)
m=bpy.data.materials.new('ground');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links.new;p=next(n for n in N if n.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=.9;p.inputs['Specular IOR Level'].default_value=.2
def at(n):a=N.new('ShaderNodeAttribute');a.attribute_name=n;return a.outputs['Fac']
def noise(sc,det=8):
    g=N.new('ShaderNodeNewGeometry');n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=det;n.inputs['Roughness'].default_value=.68;L(g.outputs['Position'],n.inputs['Vector']);return n.outputs[0]
def ramp(f,*st):
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(st):e.new(.5)
    for q,(pos,c)in zip(e,st):q.position=pos;q.color=(*c,1)if len(c)==3 else c
    L(f,r.inputs[0]);return r.outputs[0]
def mr(f,a,b,c=0,d=1):r=N.new('ShaderNodeMapRange');L(f,r.inputs[0]);[setattr(r.inputs[i+1],'default_value',v)for i,v in enumerate((a,b,c,d))];return r.outputs[0]
def mix(f,a,b,mode='MIX'):
    x=N.new('ShaderNodeMixRGB');x.blend_type=mode
    if isinstance(f,float):x.inputs[0].default_value=f
    else:L(f,x.inputs[0])
    L(a,x.inputs[1]);L(b,x.inputs[2]);return x.outputs[0]
def math_(op,a,b):
    q=N.new('ShaderNodeMath');q.operation=op;L(a,q.inputs[0])
    if isinstance(b,float):q.inputs[1].default_value=b
    else:L(b,q.inputs[1])
    return q.outputs[0]
fine=noise(.5);mid=noise(.09)
grass=mix(mr(math_('ADD',at('dry'),mr(mid,.3,.7,-.7,.7)),-.7,1.1),ramp(fine,(.3,(.022,.035,.009)),(.7,(.065,.085,.02))),ramp(fine,(.3,(.07,.062,.022)),(.7,(.17,.145,.055))))
stone=ramp(noise(.35),(.3,(.055,.052,.048)),(.52,(.17,.162,.15)),(.7,(.3,.29,.27)))
vor=N.new('ShaderNodeTexVoronoi');vor.inputs['Scale'].default_value=.55;g=N.new('ShaderNodeNewGeometry');L(g.outputs['Position'],vor.inputs['Vector'])
sand=mix(.45,ramp(fine,(.3,(.17,.14,.1)),(.7,(.34,.29,.21))),vor.outputs['Distance'],'SOFT_LIGHT')
d=at('d');wet=mr(d,.5,4.5,.42,1)
sw=N.new('ShaderNodeMixRGB');sw.blend_type='MULTIPLY';sw.inputs[0].default_value=1;L(sand,sw.inputs[1]);L(wet,sw.inputs[2])
bed=mix(mr(d,-14,-2),ramp(mid,(.35,(.05,.06,.045)),(.65,(.15,.145,.1))),sw.outputs[0])
land=mix(mr(math_('ADD',d,mr(fine,.3,.7,-3.,3.)),8,13),bed,grass);land=mix(mr(at('rock'),.25,.6),land,stone);L(land,p.inputs['Base Color'])
b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.55;b.inputs['Distance'].default_value=1.1;L(fine,b.inputs['Height']);L(b.outputs[0],p.inputs['Normal']);me.materials.append(m)
samp=lambda A,x,y:map_coordinates(A,[(y-Y0)/ST,(x-X0)/ST],order=1)
BL=[(1246,352,34),(1120,330,30),(1175,300,28),(1095,275,24),(1160,365,22)]
# tráva
n=150000;x=rng.uniform(X0+4,X1-4,n);y=rng.uniform(Y0+4,Y1-4,n);keep=(samp(ED,x,y)>9+rng.random(n)*5)&(samp(rock,x,y)<.35+.65*(rng.random(n)<.35))&(samp(n3+n2,x,y)>-1.1-rng.random(n)*.6);x,y=x[keep],y[keep];n=len(x);z=samp(Z,x,y);dv=np.clip(.45+.22*samp(n1*.5+n2*.35,x,y)+rng.normal(0,.13,n),0,1)
B=6;c=np.repeat(np.stack([x,-y,z-.1],-1),B,0);a=rng.uniform(0,6.283,n*B);h=np.repeat(rng.uniform(.7,1.9,n),B)*rng.uniform(.7,1.2,n*B);q=np.stack([np.cos(a),np.sin(a)],-1);w=.2
VV=np.empty((n*B,3,3));VV[:,0]=c;VV[:,1]=c;VV[:,0,0]-=q[:,1]*w;VV[:,0,1]+=q[:,0]*w;VV[:,1,0]+=q[:,1]*w;VV[:,1,1]-=q[:,0]*w;VV[:,2]=c;VV[:,2,:2]+=q*h[:,None]*.8;VV[:,2,2]+=h
tris('grass',VV,np.repeat(dv,B),leafmat([(.03,.055,.012),(.085,.12,.028),(.21,.19,.07)]),s);print('grass',n,flush=True)
# kameny
ico=bmesh.new();bmesh.ops.create_icosphere(ico,subdivisions=2,radius=1);ico.verts.ensure_lookup_table();iv=np.array([v.co for v in ico.verts]);it=np.array([[v.index for v in f.verts]for f in ico.faces])
T=[];C=[]
for _ in range(60000):
    X,Y=rng.uniform(X0+4,X1-4),rng.uniform(Y0+4,Y1-4);e=samp(ED,np.array([X]),np.array([Y]))[0];r=samp(rock,np.array([X]),np.array([Y]))[0];nn=samp(n2,np.array([X]),np.array([Y]))[0]
    if -9<e<9 and nn>-.1 and rng.random()<.5:sz=rng.gamma(1.6,.75)+.4
    elif r>.4 and rng.random()<.42:sz=rng.gamma(2,.9)+.5
    elif e>12 and rng.random()<.006:sz=rng.gamma(2,.6)+.4
    else:continue
    sz=min(sz,5.5);z0=samp(Z,np.array([X]),np.array([Y]))[0];k=rng.normal(size=(4,3));dd=1+sum(.13*np.sin(iv@k[i]*2+i)for i in range(4));vv=np.sign(iv)*np.abs(iv)**.8*dd[:,None]*sz*np.array([rng.uniform(.8,1.3),rng.uniform(.7,1.1),.62]);A=rng.uniform(0,6.3);R=np.array([[math.cos(A),-math.sin(A),0],[math.sin(A),math.cos(A),0],[0,0,1]]);T.append((vv@R.T+[X,-Y,z0+.1*sz])[it]);C.append(np.full(len(it),np.clip(rng.normal(.5,.2),0,1)*(.45 if e<3 else 1)))
rk=tris('rocks',np.concatenate(T),np.concatenate(C),leafmat([(.03,.03,.024),(.1,.097,.08),(.19,.18,.155)],.85),s);print('rocks',len(T),flush=True)
# přístav
M=Model(s);con=mat((.36,.35,.33),.85,0,.2,.12,.3);wood=mat((.2,.14,.09),.8,0,.3,.7,.3);zz=lambda x,y:float(samp(Z,np.array([x*1.]),np.array([y*1.]))[0])
M.box(1187,-425,-12,126,24,16,con,.4);M.box(1187,-436,3.6,126,1.2,.9,mat((.55,.42,.06),.7),.1)
for x in range(1130,1250,12):M.cyl(x,-437,-6,.9,9,wood);M.cyl(x+5,-434.5,4,.5,1.2,mat((.05,.05,.05),.5,.5))
def crane(x,y,c):
    m=mat(c,.45,.2,.12);
    for a in(-5,5):
        for b in(-5,5):M.bar((x+a,-y+b,4),(x+a*.6,-y+b*.6,22),.6,m,8)
    M.box(x,-y,21,9,9,1.2,m);M.box(x,-y+1,22,6,7,5,m,.4);M.box(x+1.5,-y-3,22.5,2.6,1.4,3,mat((.02,.04,.06),.1),.1);M.bar((x,-y-2,25),(x+7,-y-30,41),.75,m,8);M.bar((x,-y+3,34),(x+7,-y-30,41),.15,m);M.bar((x,-y+3,26),(x,-y+3,34),.5,m);M.bar((x+7,-y-30,41),(x+7,-y-30,14),.12,m)
crane(1150,424,(.6,.33,.03));crane(1228,424,(.6,.33,.03))
for i in range(13):
    c=[(.4,.06,.03),(.04,.13,.3),(.05,.22,.14),(.5,.48,.44),(.5,.25,.03)][i%5];M.box(1168+(i%7)*6.2+(1 if i>6 else 0),-(417 if i<7 else 421),4,5.8,2.6 if i<7 else 2.6,2.8*(1+(i%3==0)),mat(c,.55,.2,.2,.4,.1),.15)
def house(x,y,w,d,h,col,roof=(.055,.055,.06),rot=0):
    z=zz(x,y);e=bpy.data.objects.new('h',None);s.collection.objects.link(e);e.parent=M.root;e.location=(x,-y,z);e.rotation_euler.z=rot;wa=mat(col,.75,0,.18,.6,.2,streak=True);rf=mat(roof,.8,0,.35,.6,.5);wh=mat((.7,.7,.67),.7);gl=mat((.02,.035,.05),.1)
    def A(o):o.parent=e;return o
    A(M.box(0,0,-3,w+.8,d+.8,3.8,con,.1));A(M.box(0,0,.6,w,d,h,wa,.05));g=d*.42
    me=bpy.data.meshes.new('g');me.from_pydata([(-w/2,-d/2,h+.6),(w/2,-d/2,h+.6),(w/2,d/2,h+.6),(-w/2,d/2,h+.6),(-w/2,0,h+.6+g),(w/2,0,h+.6+g)],[],[(0,1,5,4),(2,3,4,5),(1,2,5),(3,0,4)]);A(M.add(me,wa))
    for sg in(-1,1):
        v=[(-w/2-1,0,h+1.1+g),(w/2+1,0,h+1.1+g),(w/2+1,sg*(d/2+1.2),h+.35),(-w/2-1,sg*(d/2+1.2),h+.35)];me=bpy.data.meshes.new('r');me.from_pydata(v,[],[(0,1,2,3)]);q=A(M.add(me,rf));sd=q.modifiers.new('s','SOLIDIFY');sd.thickness=.5
    A(M.box(w*.22,d*.12,h+g*.5,1.8,1.8,g*.8+2.2,mat((.25,.1,.07),.9)))
    for i in range(int(w//6)):
        X=-w/2+3+i*6;A(M.box(X,-d/2-.06,2.4,2.4,.25,2.8,wh,0));A(M.box(X,-d/2-.16,2.7,1.8,.25,2.2,gl,0))
house(1095,275,22,14,8,(.36,.035,.02),rot=.15);house(1175,300,24,15,8,(.4,.36,.3),(.2,.05,.03),rot=-.12);house(1121,328,27,16,9,(.5,.29,.05),rot=.05);house(1162,357,20,12,7,(.62,.61,.57),rot=0);house(1246,346,44,22,11,(.17,.2,.22),(.2,.21,.215),rot=.03)
frame(s,RW,RW*9//16,1280,SPP,False);s.camera.location.x+=640
# střed záběru (640,360) leží v rovině z=0
s.camera.location.y+=-360
s.render.filepath=out;t0=time.time();bpy.ops.render.render(write_still=True);print('render',time.time()-t0)
if RW>1500:
    x=np.arange(0,1280,2)+1;y=np.arange(0,720,2)+1;gx,gy=np.meshgrid(x,y);np.save('D.npy',samp(ED,gx,gy))
np.savez('hz.npz',Z=Z,X0=X0,Y0=Y0,ST=ST)
