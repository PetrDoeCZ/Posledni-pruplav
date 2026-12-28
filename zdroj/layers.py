# Dlaždice povrchů a samostatné objekty krajiny, ze kterých hra skládá libovolný průplav
import sys;from flora import *;from scipy.ndimage import gaussian_filter
SRC=open('terrain.py').read();what=sys.argv[1]
def part(a,b):i=SRC.index(a);return SRC[i:SRC.index(b,i)]
s=reset();s.render.threads_mode='FIXED';s.render.threads=2;rng=np.random.default_rng(3)
ico=bmesh.new();bmesh.ops.create_icosphere(ico,subdivisions=2,radius=1);iv=np.array([v.co for v in ico.verts]);it=np.array([[v.index for v in f.verts]for f in ico.faces])
def rock(x,y,z,sz,k=1):
    q=rng.normal(size=(4,3));dd=1+sum(.13*np.sin(iv@q[i]*2+i)for i in range(4));vv=np.sign(iv)*np.abs(iv)**.8*dd[:,None]*sz*np.array([rng.uniform(.8,1.3),rng.uniform(.7,1.1),.62]);A=rng.uniform(0,6.3);R=np.array([[math.cos(A),-math.sin(A),0],[math.sin(A),math.cos(A),0],[0,0,1]])
    return (vv@R.T+[x,y,z+.1*sz])[it],np.full(len(it),np.clip(rng.normal(.55,.2),0,1)*k)
RM=lambda:leafmat([(.03,.03,.024),(.1,.097,.08),(.19,.18,.155)],.85)
def rocks(L):T,C=zip(*L);return tris('rocks',np.concatenate(T),np.concatenate(C),RM(),s)
if what in('grassA','grassB','sand','bed'):
    X0,Y0,WW,HH=-352,-212,704,424;xs=np.arange(-380,381,2);ys=np.arange(-240,241,2);XX,YY=np.meshgrid(xs,ys);ny,nx=XX.shape
    def fb(sc,o=4):
        z=np.zeros(XX.shape)
        for k in range(o):g=gaussian_filter(rng.normal(size=XX.shape),sc/2/2**k,mode='wrap');z+=.55**k*g/g.std()
        return z/z.std()
    n2,n3=fb(24),fb(9);Z=n3*.22+n2*(.5 if what[0]=='g' else .15);V=np.stack([XX,YY,Z],-1).reshape(-1,3);idx=np.arange(nx*ny).reshape(ny,nx);F=np.stack([idx[:-1,:-1],idx[:-1,1:],idx[1:,1:],idx[1:,:-1]],-1).reshape(-1,4)
    me=bpy.data.meshes.new('t');me.from_pydata(V.tolist(),[],F.tolist())
    for n,v in(('d',{'g':30,'s':5.6,'b':-20}[what[0]]+0*XX),('rock',0*XX),('dry',n2*.22+(-.35 if what=='grassA' else .75))):a=me.attributes.new(n,'FLOAT','POINT');a.data.foreach_set('value',v.astype('f').ravel())
    o=bpy.data.objects.new('t',me);s.collection.objects.link(o)
    exec(part("m=bpy.data.materials.new('ground')","samp=lambda"))
    look=lambda A,x,y:A[((y+240)/2).astype(int),((x+380)/2).astype(int)]
    if what[0]=='g':
        n=44000;x=rng.uniform(-378,378,n);y=rng.uniform(-238,238,n);k=look(n3+n2,x,y)>-1.4-rng.random(n);x,y=x[k],y[k];n=len(x);z=look(Z,x,y);dv=np.clip((.28 if what=='grassA' else .7)+.1*look(n2,x,y)+rng.normal(0,.13,n),0,1)
        exec(part("B=6;c=np.repeat(np.stack([x,-y,z-.1]","print('grass'").replace('[x,-y,z-.1]','[x,y,z-.1]'))
        rocks([rock(rng.uniform(-370,370),rng.uniform(-230,230),0,min(3,rng.gamma(2,.5)+.3))for _ in range(60)])
    else:rocks([rock(rng.uniform(-370,370),rng.uniform(-230,230),0,min(4 if what=='bed' else 1.6,rng.gamma(1.5,.45)+.25),.8)for _ in range(1500 if what=='bed' else 5000)])
    frame(s,1408,848,704,28,False);s.render.filepath=f'/home/user/r/o/L{what}.png';bpy.ops.render.render(write_still=True)
else:
    catcher(s)
    def shot(name,px,c):frame(s,px,px,c,40);s.render.filepath=f'/home/user/r/o/{name}.png';bpy.ops.render.render(write_still=True)
    for i in range(6):
        L=[];sx,sy=rng.uniform(.75,1.15),rng.uniform(.5,.9)
        for _ in range(95+i*12):
            a=rng.uniform(0,6.3);r=36*rng.random()**.75;sz=min(6.5,(rng.gamma(2.4,.95)+.7)*(1.25-.75*r/36));L.append(rock(math.cos(a)*r*sx,math.sin(a)*r*sy,.2,sz))
        o=rocks(L);shot(f'outcrop_{i}',240,120);bpy.data.objects.remove(o)
    for i in range(10):
        o=rocks([rock(rng.normal(0,2.4),rng.normal(0,2),0,rng.uniform(1.4,4.2)if j==0 else rng.uniform(.6,1.8))for j in range(1+i%4)]);shot(f'boulder_{i}',72,30);bpy.data.objects.remove(o)
    M=Model(s);con=mat((.36,.35,.33),.85,0,.2,.12,.3);wood=mat((.2,.14,.09),.8,0,.3,.7,.3);zz=lambda x,y:0.
    exec(part("def house(","house(1095"))
    for i,a in enumerate([(22,14,8,(.36,.035,.02),(.055,.055,.06),.15),(24,15,8,(.4,.36,.3),(.2,.05,.03),-.12),(27,16,9,(.5,.29,.05),(.055,.055,.06),.05),(20,12,7,(.62,.61,.57),(.06,.06,.065),0.),(44,22,11,(.17,.2,.22),(.2,.21,.215),.03)]):
        house(0,0,*a);shot(f'house_{i}',176,80)
        for q in[q for q in s.collection.objects if q.type in('MESH','EMPTY')and q is not M.root and not q.is_shadow_catcher]:bpy.data.objects.remove(q)
    exec(part("M.box(1187,-425","def house("))
    M.root.location=(-1187,425,0);shot('quay',360,170)
    # letoun
    for q in list(M.root.children):bpy.data.objects.remove(q)
    for q in[q for q in s.collection.objects if q.type=='MESH']:bpy.data.objects.remove(q)
    M.root.location=(0,0,0);jt=mat((.3,.34,.38),.4,.3,.12,.3);dk=mat((.05,.055,.06),.4,.4);gl=mat((.02,.05,.08),.05,.3,bump=0);red=mat((.5,.04,.025),.45)
    def pl(P,z,h,m):
        n=len(P);me=bpy.data.meshes.new('p');me.from_pydata([(a,b,z)for a,b in P]+[(a,b,z+h)for a,b in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i)for i in range(n)]);return M.add(me,m,.1)
    M.ball(1,0,0,9,1.25,1.1,jt);M.box(-4,0,-1,9,2.5,1.9,jt,.6,.9);M.ball(4.2,0,.75,1.9,.62,.75,gl)
    for g in(-1,1):
        pl([(3,g*.9),(-2.6,g*8),(-5,g*8),(-4.6,g*.9)][::g],-.15,.35,jt);pl([(-6,g*.8),(-8.2,g*3.8),(-9.6,g*3.8),(-8.8,g*.8)][::g],-.1,.3,jt);o=M.box(-7,g*1.1,.6,3,.25,2.8,jt,.05,.7);o.rotation_euler.x=-g*.3;M.box(-4,g*5.6,.22,1.6,1.6,.06,red,0);M.cyl(-3.4,g*3.6,-.7,.4,4,dk,axis='x',n=10);M.cyl(-9.2,g*.65,0,.62,1,dk,axis='x',n=14)
    frame(s,110,110,28,28)
    for i in range(24):M.root.rotation_euler.z=-i/24*2*PI;s.render.filepath=f'/home/user/r/o/jet_{i:02d}.png';bpy.ops.render.render(write_still=True)
print('DONE',what)
