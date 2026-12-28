from kit import *
BZ=3.2  # výška podlahy postavení
def emplacement(M,k):
    con=mat((.33,.32,.3),.88,0,.22,.25,.35);dk=mat((.12,.12,.115),.85,0,.25,.4,.3);bag=mat((.3,.25,.16),.95,0,.25,.8,.5)
    M.cyl(0,0,-1,19,3,con,n=40,bevel=.5);M.cyl(0,0,2,15.5,1.1,dk,n=40,bevel=.2)
    if k=='mraz':
        for i in range(8):a=i*PI/4;M.box(17.2*math.cos(a),17.2*math.sin(a),2,1.6,3,2.4,mat((.6,.72,.78),.3,.1),.3,rot=a)
        return
    rnd=random.Random(3)
    for r,z,n,off in((17,2.3,22,0),(17,4.0,22,.5),(16.9,5.6,22,0)):
        for i in range(n):
            a=(i+off)/n*2*PI
            if -.35<math.sin(a+PI/2)*1 and abs(math.atan2(math.sin(a+PI/2),math.cos(a+PI/2)))<.42:continue
            o=M.ball(r*math.cos(a),r*math.sin(a),z,1.35,2.55,.98,bag,2);o.rotation_euler.z=a+rnd.uniform(-.1,.1)
def turr(M,k,l):
    p=[(.27,.29,.29),(.13,.16,.075),(.075,.13,.2),(.33,.055,.035)][l];pm=mat(p,.5,.25,.2,.3,.08);p2=mat(tuple(c*.6 for c in p),.55,.25,.2,.3,.08);dk=mat((.035,.038,.04),.38,.7,.2);st=mat((.3,.31,.32),.35,.8,.15);br=mat((.5,.33,.09),.35,.8,.15);gl=mat((.02,.05,.07),.06,.2,bump=0)
    if k=='mraz':
        h=8+l*2;wh=mat((.62,.72,.77),.3,.15,.12);ice=mat((.45,.78,.95),.12,0,.15,.6,.3,emit=.25+.12*l);cy=mat((.1,.55,.85),.2,0,.1,emit=.9+.4*l)
        M.cyl(0,0,3,6.5+l*.5,h,wh,n=28,bevel=.6);M.ball(0,0,3+h,6.3+l*.5,6.3+l*.5,2.6,wh);M.cyl(0,0,3+h*.45,6.75+l*.5,1.2,cy,n=28)
        if l>1:M.cyl(0,0,3+h*.75,6.75+l*.5,.9,cy,n=28)
        M.cyl(0,0,5+h,1.8,2.6,cy,n=16);r=random.Random(l)
        for i in range(6+l*3):
            a=i/(6+l*3)*2*PI+r.uniform(-.1,.1);R=10.4+r.uniform(-1,1.5);hh=r.uniform(3,5+l*1.8);d=(math.cos(a)*.35,math.sin(a)*.35,1);M.cyl(R*math.cos(a),R*math.sin(a),2.6,1.5+l*.12,hh,ice,axis=d,r2=.05,n=6)
        for i in range(4):a=i*PI/2+.4;M.bar((6*math.cos(a),6*math.sin(a),4),(13*math.cos(a),13*math.sin(a),3.6),.65,st,10)
        return
    z=BZ;M.cyl(0,0,z,8.5,1.2,dk,n=32,bevel=.2)
    if k=='delo':
        s=1+l*.05;n=2 if l>1 else 1;M.box(-1,0,z+1,14*s,11*s,6*s,pm,1.6,.78);M.box(-6.5*s,0,z+1.6,5,8,4.4,p2,.8,.85);M.cyl(-2,2.4,z+6.6*s,1.7,.8,p2,n=20,bevel=.2);M.box(1,-3,z+6.6*s,2.4,1.4,.8,gl,.1)
        for i in range(n):
            y=(i-(n-1)/2)*4.4;M.cyl(4.5*s,y,z+4,1.75,6,p2,axis=(1,0,.05),n=20,bevel=.2);M.cyl(8,y,z+4.2,1.05+.08*l,17+l,st if l<3 else dk,axis=(1,0,.05),r2=.9,n=18);M.cyl(24+l,y,z+5,1.5,3,dk,axis=(1,0,.05),n=18,bevel=.2)
        if l:M.box(0,5.6*s,z+2,6,1.4,2.4,p2,.3);M.box(0,-5.6*s,z+2,6,1.4,2.4,p2,.3)
    if k=='kulomet':
        n=[2,2,4,4][l];M.box(-1.5,0,z+1,8,9,3,p2,.6,.85);M.box(1.2,0,z+3.2,1,12.5+l*.6,5.6,pm,.3,.92,);M.box(-5,0,z+2,4,3.4,4,mat((.05,.05,.05),.8),.5)
        for i in range(n):
            y=((i%2)-.5)*4.6+(0 if n==2 else 0);zz=z+5+(2.6*(i//2));M.box(-2,y,zz-.9,7,1.7,1.9,dk,.2);M.cyl(1.5,y,zz,.62,8,st,axis='x',n=12);M.cyl(9,y,zz,.34,9+l,dk,axis='x',n=10);M.cyl(17+l,y,zz,.6,1.5,dk,axis='x',n=10)
        for sg in(-1,1):M.box(-2.4,sg*6.2,z+2.2,4.6,2.6,3.4,mat((.14,.16,.07),.7),.2);M.bar((-1.6,sg*5,z+5.4),(-1.6,sg*3,z+5.6),.5,br)
        M.ball(-6,0,z+7.6,1.4,1.7,1.2,mat((.11,.13,.06),.6));M.box(-5.6,0,z+4.6,2.2,3.6,2.2,mat((.13,.13,.08),.9),.6)
    if k=='pumy':
        n=2 if l<2 else 3;M.box(-1,0,z+1,17,13+l,3.2,pm,.7,.93);M.box(-7,0,z+4,3,10,3.4,p2,.5,.9);bar=mat((.5,.22,.03),.5,.2,.2)
        for i in range(n):
            y=(i-(n-1)/2)*4.7;M.bar((-5,y,z+4.6),(8,y,z+9),.55,dk,8);M.cyl(-3.5,y,z+6,1.95,5,bar,axis=(1,0,.33),n=20,bevel=.25);M.cyl(3.2,y,z+8.3,1.95,5,bar,axis=(1,0,.33),n=20,bevel=.25);M.cyl(-1.2,y,z+6.8,2.02,.5,dk,axis=(1,0,.33),n=20);M.cyl(5.6,y,z+9.1,2.02,.5,dk,axis=(1,0,.33),n=20)
    if k=='mozdir':
        r=3+l*.35;M.box(-1,0,z+1,17,15,3,pm,.8,.9)
        for sg in(-1,1):M.box(-1,sg*(r+1.6),z+3.6,9,2,7+l*.4,p2,.5,.6)
        d=(.62,0,.78);M.cyl(-4,0,z+3.6,r+.7,7,pm,axis=d,n=28,bevel=.3);M.cyl(-.5,0,z+8,r,12+l,st if l<3 else dk,axis=d,r2=r*.92,n=28);e=12+l;q=(-.5+.62*e,0,z+8+.78*e);M.cyl(*q,r+.35,1.5,dk,axis=d,n=28);M.cyl(q[0]+.62*1.45,0,q[2]+.78*1.45,r*.72,.12,mat((.004,.004,.004),1),axis=d,n=28)
        for y in(-5,0,5):M.cyl(-8,y,z+4,1.1,3.8,br,n=12)
    if k=='rail':
        L=30+l*2;cy=mat((.1,.8,.95),.2,0,.1,emit=2+l*.8,bump=0);M.box(-5,0,z+1,14,12+l*.6,6,pm,1.2,.85);M.box(-10,0,z+2,5,9,6.4,p2,.7,.9)
        for y in(-2,2):M.box(L/2-4,y,z+5.4,L,1.5,3.4,st if l<3 else dk,.3)
        M.box(L/2-4,0,z+6,L-1,1.3,1.4,cy,.1)
        for i in range(4+l):M.box(3+i*(L-10)/(3+l),0,z+4.8,1.5,6.6,4.8,p2,.4)
        for y in(-3.6,3.6):M.cyl(-6,y,z+7,1.3,2.6,cy,n=16);M.cyl(-6,y,z+9.4,1.6,.6,dk,n=16)
