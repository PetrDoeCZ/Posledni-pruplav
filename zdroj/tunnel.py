# Skalní tunel: portál míří k divákovi (jih), otvor zůstává průhledný, takže jím loď vpluje pod skálu
from flora import *;from scipy.ndimage import gaussian_filter
import sys
SPP=int(sys.argv[1]);s=reset();catcher(s);rng=np.random.default_rng(12)
OW,OH=54,33   # půlšířka a výška otvoru
arch=lambda x:OH*(1-(abs(x)/OW)**2.6)**.5 if abs(x)<OW else 0
# hora
ST=1.5;xs=np.arange(-124,124.1,ST);ys=np.arange(-26,132.1,ST);X,Y=np.meshgrid(xs,ys);ny,nx=X.shape
def fb(sc,o=5):
    z=np.zeros(X.shape)
    for k in range(o):g=gaussian_filter(rng.normal(size=X.shape),sc/ST/2**k,mode='nearest');z+=.55**k*g/g.std()
    return z/z.std()
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
n1,n2=fb(22),fb(7)
prof=sm(118,62,np.abs(X)+n1*6)*sm(130,55,Y+n1*7)
Z=prof*(43+13*sm(0,35,Y)+n1*3.2+n2*1.5)
side=sm(OW+3,OW+16,np.abs(X));front=np.where(Y<3,side*sm(-26,1,Y+n2*2-np.abs(X)*.04),1);Z=Z*front+n2*.35*prof-.6
V=np.stack([X,Y,Z],-1).reshape(-1,3);idx=np.arange(nx*ny).reshape(ny,nx);F=[]
for j in range(ny-1):
    for i in range(nx-1):
        cx,cy=xs[i]+ST/2,ys[j]+ST/2
        if abs(cx)<OW+4 and cy<3:continue     # před portálem nic
        if Z[j:j+2,i:i+2].max()<-.2:continue
        F.append((idx[j,i],idx[j,i+1],idx[j+1,i+1],idx[j+1,i]))
me=bpy.data.meshes.new('hill');me.from_pydata(V.tolist(),[],F)
for p in me.polygons:p.use_smooth=True
o=bpy.data.objects.new('hill',me);s.collection.objects.link(o)
gy,gx=np.gradient(Z,ST);slope=np.hypot(gx,gy);rk=sm(.42,.95,slope+n2*.16+n1*.1)
a=me.attributes.new('rk','FLOAT','POINT');a.data.foreach_set('value',rk.astype('f').ravel())
m=bpy.data.materials.new('hill');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links.new;p=next(n for n in N if n.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=.9;p.inputs['Specular IOR Level'].default_value=.2
g=N.new('ShaderNodeNewGeometry')
def noise(sc,z=1):
    mp=N.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1,z);L(g.outputs['Position'],mp.inputs[0]);n=N.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=sc;n.inputs['Detail'].default_value=9;n.inputs['Roughness'].default_value=.68;L(mp.outputs[0],n.inputs['Vector']);return n.outputs[0]
def ramp(f,*st):
    r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements
    while len(e)<len(st):e.new(.5)
    for q,(pos,c)in zip(e,st):q.position=pos;q.color=(*c,1)
    L(f,r.inputs[0]);return r.outputs[0]
fine=noise(.5);st=noise(.16,2.4);A=N.new('ShaderNodeAttribute');A.attribute_name='rk'
mx=N.new('ShaderNodeMixRGB');L(A.outputs['Fac'],mx.inputs[0]);L(ramp(fine,(.3,(.03,.042,.012)),(.7,(.10,.105,.03))),mx.inputs[1]);L(ramp(st,(.3,(.045,.043,.038)),(.5,(.13,.125,.11)),(.7,(.25,.24,.215))),mx.inputs[2]);L(mx.outputs[0],p.inputs['Base Color'])
b=N.new('ShaderNodeBump');b.inputs['Strength'].default_value=.8;b.inputs['Distance'].default_value=1.6;L(st,b.inputs['Height']);L(b.outputs[0],p.inputs['Normal']);me.materials.append(m)
look=lambda G,x,y:G[((y+26)/ST).astype(int),((x+124)/ST).astype(int)]
# tráva, kameny, stromy
n=16000;x=rng.uniform(-120,120,n);y=rng.uniform(4,128,n);k=(look(rk,x,y)<.45)&(look(prof,x,y)>.03);x,y=x[k],y[k];n=len(x);z=look(Z,x,y);B=6;c=np.repeat(np.stack([x,y,z-.1],-1),B,0);an=rng.uniform(0,6.283,n*B);h=np.repeat(rng.uniform(.8,2,n),B);q=np.stack([np.cos(an),np.sin(an)],-1);w=.2
VV=np.empty((n*B,3,3));VV[:]=c[:,None];VV[:,0,0]-=q[:,1]*w;VV[:,0,1]+=q[:,0]*w;VV[:,1,0]+=q[:,1]*w;VV[:,1,1]-=q[:,0]*w;VV[:,2,:2]+=q*h[:,None]*.8;VV[:,2,2]+=h
tris('grass',VV,np.repeat(np.clip(.4+rng.normal(0,.15,n),0,1),B),leafmat([(.03,.055,.012),(.085,.12,.028),(.21,.19,.07)]),s)
ico=bmesh.new();bmesh.ops.create_icosphere(ico,subdivisions=2,radius=1);iv=np.array([v.co for v in ico.verts]);it=np.array([[v.index for v in f.verts]for f in ico.faces]);T=[];C=[]
for _ in range(900):
    X0,Y0=rng.uniform(-120,120),rng.uniform(-24,128);pp=look(prof,np.array([X0]),np.array([Y0]))[0];zz=look(Z,np.array([X0]),np.array([Y0]))[0]
    if abs(X0)<OW+9 and Y0<8 or pp<.02 or zz<-.3:continue
    base=pp<.35 or Y0<0;sz=min(6,rng.gamma(2,1.15 if base else .6)+.4)
    if not base and rng.random()<.6:continue
    K=rng.normal(size=(4,3));dd=1+sum(.13*np.sin(iv@K[i]*2+i)for i in range(4));vv=np.sign(iv)*np.abs(iv)**.8*dd[:,None]*sz*np.array([rng.uniform(.8,1.3),rng.uniform(.7,1.1),.7]);T.append((vv+[X0,Y0,zz+.1*sz])[it]);C.append(np.full(len(it),np.clip(rng.normal(.55,.2),0,1)))
tris('rocks',np.concatenate(T),np.concatenate(C),leafmat([(.035,.034,.029),(.12,.115,.1),(.23,.22,.195)],.85),s)
pn=leafmat(PINE);lv=leafmat(LEAF);P=[]
for _ in range(900):
    X0,Y0=rng.uniform(-104,104),rng.uniform(16,116)
    if look(rk,np.array([X0]),np.array([Y0]))[0]>.5 or look(prof,np.array([X0]),np.array([Y0]))[0]<.12 or any(math.hypot(X0-a,Y0-b)<10 for a,b in P):continue
    P.append((X0,Y0));zz=look(Z,np.array([X0]),np.array([Y0]))[0];pine=rng.random()<.8;v,cc=conifer(rng,rng.uniform(18,28),rng.uniform(5.5,7.5)) if pine else broad(rng,11,5,2200,.7);tris('t',v+np.array([X0,Y0,zz-.6]),cc,pn if pine else lv,s)
    if len(P)>24:break
# betonový portál
M=Model(s);con=mat((.4,.39,.36),.85,0,.22,.12,.3,streak=True);dc=mat((.2,.195,.18),.9,0,.3,.2,.3,streak=True);yl=mat((.62,.42,.04),.6,0,.12);bk=mat((.03,.03,.03),.7);lamp=mat((1,.78,.42),.3,emit=9,bump=0);red=mat((.9,.06,.03),.3,emit=5,bump=0)
def facade(y0,y1,top,wide,m,k=0):
    n=56;xx=[-OW-k+(2*(OW+k))*i/n for i in range(n+1)];lo=[(arch(q*OW/(OW+k)))*(1+k/OH) for q in xx];v=[];f=[]
    pts=[(-wide,-3,)]+[(xx[0],-3)]+list(zip(xx,lo))+[(xx[-1],-3),(wide,-3),(wide,top),(-wide,top)]
    v=[(a,y0,b)for a,b in pts]+[(a,y1,b)for a,b in pts];K=len(pts);f=[tuple(range(K)),tuple(range(2*K-1,K-1,-1))]+[(i,K+i,K+(i+1)%K,(i+1)%K)for i in range(K)]
    me=bpy.data.meshes.new('p');me.from_pydata(v,[],f);bm=bmesh.new();bm.from_mesh(me);bmesh.ops.triangulate(bm,faces=[q for q in bm.faces if len(q.verts)>4]);bmesh.ops.recalc_face_normals(bm,faces=bm.faces);bm.to_mesh(me);bm.free();return M.add(me,m)
facade(-3,5,43,OW+13,con);facade(-4.2,-3,OH+3.4,OW+3.2,dc)
M.box(0,1,43,2*(OW+14.5),10,2.4,con,.4);M.box(0,-3.6,41.6,2*(OW+13.5),1.2,1.6,dc,.2)
for i in range(15):M.box(-49+i*7,-4.6,37.6,3.6,.5,2.4,yl if i%2 else bk,0)
for sg in(-1,1):
    M.box(sg*(OW+8.5),-1,-3,11,11,50,con,.6,.94);M.cyl(sg*(OW+8.5),-1,46.6,1.7,1.6,bk);M.ball(sg*(OW+8.5),-1,49,1.7,1.7,1.7,red);M.box(sg*(OW+4),-14,-3,5,24,7.5,con,.4)
    for i in range(3):M.cyl(sg*(OW+4),-24+i*7,4.4,.7,1.6,bk)
for q in(-36,-18,0,18,36):M.cyl(q,-5.6,arch(q)+2.2,1.15,.9,bk);M.ball(q,-5.6,arch(q)+1.8,1.05,1.05,.8,lamp)
for i in range(23):M.bar((-66+i*6,-2.6,45.4),(-66+i*6,-2.6,49),.22,bk,5)
for h in(47.2,49):M.bar((-66,-2.6,h),(66,-2.6,h),.2,bk,5)
# neprůhledná tma v hloubi tunelu
M.box(0,26,-1,2*OW+6,1,46,mat((.002,.002,.002),1),0)
frame(s,600,600,300,SPP);s.camera.location.y+=45;s.render.filepath='/home/user/r/o/tunnel.png';bpy.ops.render.render(write_still=True);print('DONE tunnel',len(P))
