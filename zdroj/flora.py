from kit import *
import numpy as np
def leafmat(cols,rough=.7,trans=.25):
    m=bpy.data.materials.new('leaf');m.use_nodes=True;t=m.node_tree;N=t.nodes;L=t.links.new;p=next(n for n in N if n.type=='BSDF_PRINCIPLED')
    a=N.new('ShaderNodeAttribute');a.attribute_name='v';r=N.new('ShaderNodeValToRGB');e=r.color_ramp.elements;e[0].color=(*cols[0],1);e[1].color=(*cols[-1],1)
    for i,c in enumerate(cols[1:-1]):q=e.new((i+1)/(len(cols)-1));q.color=(*c,1)
    L(a.outputs['Fac'],r.inputs[0]);L(r.outputs[0],p.inputs['Base Color']);p.inputs['Roughness'].default_value=rough;p.inputs['Specular IOR Level'].default_value=.25
    return m
def tris(name,V,val,m,sc):
    "V: (n,3,3) trojúhelníky, val: (n,) hodnota barvy"
    n=len(V);me=bpy.data.meshes.new(name);me.vertices.add(n*3);me.vertices.foreach_set('co',V.astype('f').ravel());me.loops.add(n*3);me.loops.foreach_set('vertex_index',np.arange(n*3,dtype='i'))
    me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(n,dtype='i')*3);me.update();a=me.attributes.new('v','FLOAT','POINT');a.data.foreach_set('value',np.repeat(val,3).astype('f'));me.materials.append(m);me.validate()
    o=bpy.data.objects.new(name,me);sc.collection.objects.link(o);return o
def conifer(rng,H=34,R=9):
    V=[];C=[];w=int(H*.62)
    for k in range(w):
        u=k/(w-1);z=3+(H-3)*u;r=R*(1-u)**.85*(.85+.3*rng.random())+.5;nb=int(7+5*(1-u))
        for a in rng.random()*6.3+np.arange(nb)/nb*6.283+rng.normal(0,.12,nb):
            rr=r*(.75+.4*rng.random());d=np.array([math.cos(a),math.sin(a),0]);s=np.array([-d[1],d[0],0]);dr=.38+.15*rng.random()
            nt=max(3,int(rr*1.5))
            for i in range(nt):
                q=(i+.4)/nt;c=d*rr*q+np.array([0,0,z-dr*rr*q*q]);ln=(1.9*(1-q)+.65)*(.8+.4*rng.random())
                for sg in(-1,1):
                    tip=c+s*sg*ln+d*ln*.75+np.array([0,0,-.25*ln+rng.normal(0,.15)]);V.append([c-d*.38,c+d*.5,tip]);C.append(np.clip(.25+.5*q+rng.normal(0,.13),0,1))
    return np.array(V),np.array(C)
def broad(rng,H=20,R=8,n=5200,leaf=.75):
    bl=[(rng.normal(0,R*.42),rng.normal(0,R*.42),H*(.5+.35*rng.random()),R*(.38+.25*rng.random()))for _ in range(9)]+[(0,0,H*.72,R*.62)]
    V=[];C=[]
    for i in range(n):
        x,y,z,r=bl[i%len(bl)];d=rng.normal(size=3);d/=np.linalg.norm(d);d[2]=abs(d[2])*.9-.15;p=np.array([x,y,z])+d*r*(.8+.25*rng.random());a=rng.normal(size=3);a/=np.linalg.norm(a);b=np.cross(d,a);b/=np.linalg.norm(b)+1e-6
        s=leaf*(.7+.6*rng.random());V.append([p-a*s*.5,p+b*s,p+a*s*.7]);C.append(np.clip(.45+.25*d[2]+rng.normal(0,.16),0,1))
    return np.array(V),np.array(C)
PINE=[(.008,.02,.012),(.018,.045,.02),(.04,.078,.028)];LEAF=[(.02,.045,.008),(.055,.105,.018),(.12,.17,.035)];GOLD=[(.07,.06,.01),(.16,.14,.02),(.28,.22,.04)]
