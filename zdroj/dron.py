# Odpalovač dronů (věž, 4 úrovně × 16 směrů) a letící dron (24 směrů). Spuštění: dron.py lv 0 1 2 3 | dron.py let
import sys
from towers import *
def flat(M,P,z,h,m,x=0,y=0,k=1,par=None):
    n=len(P);me=bpy.data.meshes.new('p');me.from_pydata([(x+a*k,y+b*k,z)for a,b in P]+[(x+a*k,y+b*k,z+h)for a,b in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i)for i in range(n)]);return M.add(me,m,.12)
def dron(M,x,y,z,k,body,trim,red,dk):
    "delta křídlo s tlačnou vrtulí, příď k +x"
    flat(M,[(6.6,0),(-4.2,7.4),(-6.2,7.4),(-5.2,0),(-6.2,-7.4),(-4.2,-7.4)],z,.55*k,body,x,y,k)
    M.ball(x+1.2*k,y,z+.5*k,7*k,1.25*k,1.15*k,body);M.ball(x+6.9*k,y,z+.5*k,1.5*k,.8*k,.75*k,dk)
    for g in(-1,1):
        o=M.box(x-5.2*k,y+g*7.3*k,z-.4*k,2.8*k,.35*k,2.6*k,trim,.08,.75);flat(M,[(-3.3,g*5.2),(-4.3,g*6.9),(-5.3,g*6.9),(-5,g*5.2)][::g],z+.56*k,.08,red,x,y,k)
    M.cyl(x-6.6*k,y,z+.5*k,.75*k,1.6*k,dk,axis='x',n=14);M.box(x-7.2*k,y,z+.3*k,.25*k,5*k,.45*k,trim,.05)
def launcher(M,l):
    p=[(.27,.29,.29),(.13,.16,.075),(.075,.13,.2),(.33,.055,.035)][l];pm=mat(p,.5,.25,.2,.3,.08);p2=mat(tuple(c*.6 for c in p),.55,.25,.2,.3,.08);dk=mat((.035,.038,.04),.38,.7,.2);st=mat((.3,.31,.32),.35,.8,.15)
    body=mat((.62,.63,.6),.5,.1,.1,.4,.05);red=mat((.55,.05,.03),.45);z=BZ
    M.cyl(0,0,z,8.5,1.2,dk,n=32,bevel=.2);M.box(-1,0,z+1,19,13+l*1.2,2.6,pm,.7,.94);M.box(-9.2,0,z+1.4,4.2,9,4.6,p2,.6,.88);M.cyl(-9.2,3,z+6,.3,5.5,dk,n=8);M.ball(-9.2,-2.6,z+6.4,1.5,1.5,1,dk)
    S=[[(3,0,1.12)],[(3.2,4.6,.78),(3.2,-4.6,.78)],[(6,0,.78),(-1.2,6.2,.72),(-1.2,-6.2,.72)],[(7,4.8,.74),(7,-4.8,.74),(-3,4.8,.74),(-3,-4.8,.74)]][l]
    for x,y,k in S:
        for g in(-1,1):M.bar((x-7*k,y+g*1.5*k,z+3.8),(x+6.5*k,y+g*1.5*k,z+6.2),.42,st,8)
        for q in(-4,3):M.box(x+q*k,y,z+3.2,1,4.4*k,2+.17*(q+4),dk,.2)
        dron(M,x,y,z+6.6,k,body,p2,red,dk)
if __name__=='__main__':
    s=reset();s.render.threads_mode='FIXED';s.render.threads=1;catcher(s);M=Model(s);a=sys.argv[1:]
    def shot(f):s.render.filepath=f'/home/user/r/o/{f}.png';bpy.ops.render.render(write_still=True)
    if a[0]=='let':
        dron(M,0,0,0,1.05,mat((.66,.67,.63),.45,.1,.1,.4,.05),mat((.2,.23,.25),.5,.3),mat((.6,.05,.03),.45),mat((.04,.045,.05),.4,.4));frame(s,110,110,28,28)
        for i in ([int(a[1])]if len(a)>1 else range(24)):M.root.rotation_euler.z=-i/24*2*PI;shot(f'dron_{i:02d}')
    else:
        L=[int(q)for q in a[1].split(',')];I=[int(q)for q in a[2].split(',')]if len(a)>2 else range(16);frame(s,176,176,84,16)
        for l in L:
            launcher(M,l)
            for i in I:M.root.rotation_euler.z=-i/16*2*PI;shot(f'Tdron{l}_{i:02d}')
            for q in list(M.root.children):bpy.data.objects.remove(q)
