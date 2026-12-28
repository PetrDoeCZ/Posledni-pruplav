# Statická íránská vlajka na betonovém podstavci s pytli, stejný materiál, světlo i kamera jako zbraně.
# Potisk látky je vlajka.png. Spuštění: flag.py [výstup.png]
import sys,os
from towers import *
HERE=os.path.dirname(os.path.abspath(__file__))
def cloth(M,H,w,h,z0,par):
    "látka s pevnými záhyby, u žerdi napnutá, volný cíp mírně padá"
    nx,ny=72,30;v=[];f=[];uv=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u=i/nx;t=j/ny;a=u*9.5+t*1.3;y=math.sin(a)*1.9*u**.6+math.sin(u*17+t*3)*.35*u
            v.append((.9+u*w*.94,y,z0+t*h-u*u*3.2-math.sin(a+.6)*.55*u));uv.append((u,t))
    for j in range(ny):
        for i in range(nx):a=j*(nx+1)+i;f.append((a,a+1,a+nx+2,a+nx+1))
    me=bpy.data.meshes.new('v');me.from_pydata(v,[],f);l=me.uv_layers.new()
    for q in me.loops:l.data[q.index].uv=uv[q.vertex_index]
    m=bpy.data.materials.new('latka');m.use_nodes=True;N=m.node_tree.nodes;L=m.node_tree.links.new;p=next(n for n in N if n.type=='BSDF_PRINCIPLED');p.inputs['Roughness'].default_value=.9
    im=N.new('ShaderNodeTexImage');im.image=bpy.data.images.load(HERE+'/vlajka.png')
    # vybledlá, lehce zašpiněná látka
    ns=N.new('ShaderNodeTexNoise');ns.inputs['Scale'].default_value=.35;ns.inputs['Detail'].default_value=8;r=N.new('ShaderNodeValToRGB');r.color_ramp.elements[0].color=(.42,.39,.34,1);r.color_ramp.elements[1].color=(.8,.78,.74,1);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.65
    tc=N.new('ShaderNodeTexCoord');L(tc.outputs['Object'],ns.inputs['Vector']);L(ns.outputs[0],r.inputs[0])
    mx=N.new('ShaderNodeVectorMath');mx.operation='MULTIPLY';L(im.outputs[0],mx.inputs[0]);L(r.outputs[0],mx.inputs[1]);L(mx.outputs[0],p.inputs['Base Color'])
    return M.add(me,m,smooth=True,par=par)
if __name__=='__main__':
    s=reset();catcher(s);M=Model(s);con=mat((.33,.32,.3),.88,0,.22,.25,.35);bag=mat((.3,.25,.16),.95,0,.25,.8,.5);st=mat((.3,.31,.32),.35,.8,.15);dk=mat((.035,.038,.04),.38,.7,.2)
    M.cyl(0,0,-1,5.2,2.6,con,n=32,bevel=.4);M.cyl(0,0,1.4,1.7,1.6,dk,n=20,bevel=.2)
    for i in range(9):
        a=i/9*2*PI;o=M.ball(5.1*math.cos(a),5.1*math.sin(a),.8,1.2,1.9,.9,bag,2);o.rotation_euler.z=a
    # žerď se pro pohled shora odklání dozadu, jinak by byla vlajka vidět jen z hrany
    e=bpy.data.objects.new('e',None);s.collection.objects.link(e);e.parent=M.root;e.location=(0,0,1.5);e.rotation_euler=(-math.radians(38),0,0)
    H=38;M.cyl(0,0,0,.62,H,st,r2=.42,n=16).parent=e;M.ball(0,0,H+.5,.95,.95,.95,mat((.5,.33,.09),.35,.8,.15)).parent=e
    cloth(M,H,26,15,H-15.8,e)
    M.root.location=(-14,-6,0)  # místo pro stín; hra posouvá snímek zpět
    frame(s,270,270,90,96);s.render.filepath=sys.argv[1] if len(sys.argv)>1 else '/home/user/r/o/flag.png';bpy.ops.render.render(write_still=True)
