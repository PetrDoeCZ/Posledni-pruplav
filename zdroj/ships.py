from kit import *
GREY=lambda:mat((.27,.31,.34),.5,.2,.16,.12,.05,streak=True)
def rails(M,secs,m,a=.06,b=.9,h=1.4):
    n=len(secs)
    for sg in(-1,1):
        prev=None
        for i in range(int(n*a),int(n*b),2):
            x,w,z,_=secs[i];p=(x,sg*(w-.25),z+h);M.bar((x,sg*(w-.25),z),p,.07,m,4)
            if prev:M.bar(prev,p,.06,m,4)
            prev=p
def windows(M,x,y,z,sx,sy,m):M.box(x,y,z,sx,sy,.8,m,.05)
def turret(M,x,z,s,m,dark,n=2,d=1,L=9):
    M.cyl(x,0,z-.8,2.7*s,1.2,m,n=24);M.box(x-.3*d*s,0,z,5.6*s,(3.2+n*.85)*s,2.2*s,m,.5*s,.8)
    for i in range(n):
        y=(i-(n-1)/2)*1.35*s;M.cyl(x+2*d*s,y,z+1.1*s,.34*s,L*s,dark,axis=(d,0,.09),r2=.24*s,n=10);M.cyl(x+2*d*s,y,z+1.1*s,.52*s,L*.28*s,m,axis=(d,0,.09),n=10)
def mast(M,x,z,h,m,arm=3):
    M.bar((x,0,z),(x,0,z+h),.22,m);M.bar((x,-arm,z+h*.7),(x,arm,z+h*.7),.13,m);M.bar((x-1.3,0,z),(x,0,z+h*.7),.12,m);M.box(x,0,z+h*.85,.5,3.2,1,m,.1)
def funnel(M,x,z,r,h,m,dk,stretch=1.5):
    o=M.cyl(x,0,z,r,h,m,r2=r*.88,n=24);o.scale=(stretch,1,1);o=M.cyl(x,0,z+h-.8,r*.93,1,dk,n=24);o.scale=(stretch,1,1)
def raft(M,x,y,z,m,L=3.4):M.cyl(x-L/2,y,z+.7,.75,L,m,axis='x',n=12)
def build(M,k):
    dk=mat((.035,.04,.045),.5,.4,.2);gl=mat((.02,.045,.06),.08,.3,.05,bump=0);wt=mat((.72,.74,.73),.4,0,.07,.25,.03,streak=True);red=mat((.5,.04,.025),.45,0,.15);bt=mat((.17,.035,.025),.6,0,.2);org=mat((.8,.2,.03),.5,0,.1)
    deckg=mat((.12,.14,.15),.8,0,.2,.5,.1);g=GREY();lg=mat((.4,.44,.46),.5,.1,.12,.15,.04,streak=True)
    wood=mat((.36,.22,.11),.7,0,.25,.9,.2)
    if k=='clun':
        S=hull(30,11,2.7,.5,.5,.86,.75);M.loft(S,wt,mat((.45,.46,.45),.7,0,.1),red)
        for sg in(-1,1):
            pr=None
            for i in range(1,43,2):
                x,w,z,_=S[i];p=(x,sg*w*.94,z+.2)
                if pr:M.bar(pr,p,.95 if i<34 else .8,red if i>36 else dk,10)
                pr=p
        M.box(-1.5,0,2.6,5,4.2,2.4,wt,.5,.8);M.box(1.2,0,4.6,.4,4,1.8,gl,.05,rot=0);M.box(-7,0,2.6,3,6,1.5,mat((.05,.1,.2),.8),.4);M.box(-3.8,0,2.6,1.6,4,2.6,mat((.05,.1,.2),.8),.4)
        for y in(-1.9,1.9):M.box(-15.8,y,1,3,1.9,3.6,dk,.5,.8);M.box(-15.8,y,4.4,2.2,1.4,.3,wt,.1)
        for y,c in((-1,(.5,.08,.04)),(1.1,(.05,.12,.3))):M.ball(-3.4,y,5.6,.9,1,1.3,mat(c,.9));M.ball(-3.3,y,7.2,.6,.6,.7,mat((.5,.3,.2),.7))
        M.bar((-8.5,-3,3),(-8.5,-3,7),.15,wt);M.bar((-8.5,3,3),(-8.5,3,7),.15,wt);M.bar((-8.5,-3,7),(-8.5,3,7),.2,wt);M.ball(7,0,3.2,1.6,1.2,.3,gl)
    if k in('sabot','raft'):
        bk=mat((.03,.034,.038),.5,.15,.25,.3,.1);cm=mat((.07,.085,.08),.6,.1,.3,.12,.08,col2=(.02,.025,.028));rub=mat((.025,.026,.028),.75,0,.2)
        def men(P,z):
            for x,y in P:M.ball(x,y,z+1,.75,.85,1.1,bk);M.ball(x+.1,y,z+2.4,.5,.5,.55,mat((.16,.1,.07),.8));M.ball(x,y,z+2.65,.55,.55,.4,bk)
        def dinghy(cx,cy,z,L,B):
            for g in(-1,1):M.bar((cx-L/2,cy+g*B/2,z),(cx+L*.28,cy+g*B/2,z),.75,rub,12);M.bar((cx+L*.28,cy+g*B/2,z),(cx+L/2,cy,z+.35),.72,rub,12)
            M.box(cx-.4,cy,z-.6,L*.82,B,.4,mat((.09,.095,.09),.9),.1);M.box(cx-L/2,cy,z-.6,.5,B,1.4,bk,.1)
        if k=='raft':dinghy(0,0,.8,11,4.2);men([(2,-.9),(-.4,1),(-2.8,-.8)],.7);M.box(-6.3,0,.2,1.4,1,2.2,bk,.2);return
        S=hull(34,9.5,2.6,.5,.62,.8,.72);M.loft(S,cm,bk,bk);M.box(1.5,0,2.6,11,5.6,1.9,cm,.6,.72);M.box(4.6,0,3.9,2.6,4.1,.9,gl,.2,.7);mast(M,-1,4.3,4,bk,1.5);M.cyl(10,0,2.9,.9,.8,cm);M.bar((10,0,3.9),(13.6,0,4.3),.2,dk)
        dinghy(-10.5,0,3.5,9,3.6);men([(-5.6,-2.6),(-5.8,2.5),(-3.4,2.9)],2.4)
        for y in(-2,2):M.box(-16.8,y,.6,1.6,1.6,1.8,bk,.2)
    if k=='plachta':
        hw=mat((.1,.045,.02),.45,0,.2,.6);S=hull(42,12.5,4,.55,.55,.62,.72);M.loft(S,hw,wood,mat((.55,.52,.45),.6));rails(M,S,mat((.25,.13,.05),.6),.04,.92,1.3)
        M.box(-10,0,4,8,6,2.2,wood,.4,.93);M.box(-10,0,6.2,8.6,6.6,.4,mat((.45,.42,.35),.7),.1);M.box(4,0,4,5,5,1.4,wood,.3);M.bar((20,0,6),(29,0,8.5),.4,hw)
        sail=mat((.78,.73,.62),.85,0,.08,.2,.1);sm=bpy.data.materials.new('sail')
        for mx,h,ln in((-5,34,14),(9,31,11)):
            M.bar((mx,0,4),(mx,0,h),.45,hw,10);M.bar((mx,0,8),(mx-ln,9.5,8.5),.3,hw)
            v=[];f=[];nn=12
            for i in range(nn+1):
                for j in range(nn+1):
                    a,b=i/nn,j/nn;l=ln*(1-a*.55)*b;v.append((mx-l*.93,l*.72+math.sin(b*PI)*2.3*(1-a*.6)+a*2.2,9+(h-13)*a+b*a*4))
            for i in range(nn):
                for j in range(nn):q=i*(nn+1)+j;f.append((q,q+1,q+nn+2,q+nn+1))
            me=bpy.data.meshes.new('s');me.from_pydata(v,[],f);M.add(me,sail,smooth=True)
        v=[(28,0,8.3),(9.5,0,30),(11,4.5,8),(17,3.4,14)];me=bpy.data.meshes.new('j');me.from_pydata(v,[],[(0,1,3),(0,3,2),(3,1,2)]);M.add(me,sail,smooth=True)
        for sg in(-1,1):
            for mx,h in((-5,30),(9,27)):M.bar((mx-2,sg*5.6,4.3),(mx,0,h),.08,dk,4)
    if k=='korveta':
        S=hull(56,12.5,4,.45,.45,.84);M.loft(S,g,deckg,bt);rails(M,S,lg)
        turret(M,16,5.2,.75,lg,dk,1);M.box(5,0,4.2,12,9.5,3.6,lg,.4,.94);M.box(6.5,0,7.8,7.5,8,2.8,lg,.4,.9);windows(M,6.8,0,8.9,7.6,7.7,gl);M.box(6,0,10.6,5,5.5,.6,lg,.2)
        mast(M,3.5,10,9,lg);M.ball(6.4,0,12,1.3,1.3,1.3,wt);M.box(-5,0,4,8,8.2,3,lg,.4,.94);funnel(M,-5,7,1.7,3,lg,dk)
        M.cyl(-19,0,4.05,4.4,.08,mat((.6,.6,.55),.8),n=40);M.cyl(-19,0,4.1,3.9,.08,deckg,n=40)
        for a,b,c,d in((-19,-1.2,2.6,.6),(-19,1.2,2.6,.6),(-19,0,.6,2.4)):M.box(a,b,4.15,c,d,.08,wt,0)
        for y in(-4,4):raft(M,-6,y,7,wt);M.box(-11.5,y*.7,4,2,2,1.6,lg)
    if k in('ponorka','atom'):
        big=k=='atom';L,B=(86,14)if big else(54,10);bl=mat((.022,.028,.032)if big else(.075,.1,.11),.42,.1,.3,.1,.08,col2=(.045,.05,.05)if big else(.13,.13,.11));n=40;v=[];f=[];R=20
        for i in range(n+1):
            t=i/n;x=-L/2+L*t;r=B/2*(math.sqrt(max(0,1-((t-.82)/.18)**2))if t>.82 else(1 if t>.42 else math.sin(max(.0,t)/.42*PI/2)**.75));r=max(r,.1)
            for j in range(R):a=j/R*2*PI;v.append((x,r*math.cos(a),r*math.sin(a)*.95-B*.17))
        for i in range(n):
            for j in range(R):f.append((i*R+j,i*R+(j+1)%R,(i+1)*R+(j+1)%R,(i+1)*R+j))
        me=bpy.data.meshes.new('u');me.from_pydata(v,[],f);M.add(me,bl,smooth=True);dz=B*.3
        d=mat((.035,.04,.045),.85,0,.2);M.box(L*.02,0,dz-.5,L*.62,B*.36,.8,d,.3)
        sx=L*.13;o=M.cyl(sx,0,dz-1,B*.2,B*.62,bl,r2=B*.18,n=24);o.scale=(2.4,1,1);top=dz-1+B*.62
        M.box(sx+B*.12,0,top-B*.2,B*.3,B*.98,.5,bl,.15);M.bar((sx,0,top),(sx,0,top+5),.22,lg);M.bar((sx-1.4,.4,top),(sx-1.4,.4,top+3.4),.18,lg);M.box(sx+1.7,0,top-.2,1.4,1.4,.4,gl,.1)
        M.box(-L*.45,0,-B*.17,L*.05,B*1.25,.7,bl,.2);M.box(-L*.455,0,-1,L*.05,.8,B*.52,bl,.2,.7)
        if big:
            for i in range(7):
                for y in(-1.45,1.45):M.cyl(-L*.05-i*3.7,y,dz+.25,1.15,.22,mat((.09,.1,.105),.6),n=16)
        else:
            for x in(-14,-6,16):M.cyl(x,0,dz+.2,.9,.25,g,n=14)
            M.box(12.5,0,dz,1.4,1.2,1.3,g);M.bar((13,0,dz+1),(17,0,dz+1.5),.22,dk)
    if k=='oprav':
        S=hull(58,16,4.6,.4,.4,.88);M.loft(S,wt,mat((.13,.28,.2),.8,0,.15),red);rails(M,S,wt)
        M.box(-16,0,4.6,16,13,4.5,wt,.4);M.box(-15,0,9.1,12,11.5,3.4,wt,.4,.95);windows(M,-15,0,10.4,12,11.5,gl);M.box(-15,0,12.5,9,8,.7,wt,.2)
        M.box(-16,0,13.2,6,1.7,.1,red,0);M.box(-16,0,13.25,1.7,6,.1,red,0);funnel(M,-21.5,9,1.6,6,red,dk);mast(M,-11,12.5,7,wt)
        yl=mat((.75,.42,.03),.5,0,.12)
        M.cyl(0,3.5,4.6,1.5,6,yl);M.bar((0,3.5,10),(15,-1,15),.6,yl,8);M.bar((0,3.5,14),(15,-1,15),.12,dk);M.bar((0,3.5,10),(0,3.5,14),.4,yl);M.bar((15,-1,15),(15,-1,7),.1,dk);M.box(15,-1,6,2.2,2.2,1.4,org)
        for x,y,c in((6,-4,(.05,.2,.4)),(6,-1.4,(.5,.07,.04)),(11,-3,(.5,.5,.48)),(9,4,(.55,.3,.05))):M.box(x,y,4.8,5,2.3,2.3,mat(c,.6,.1),.15)
        for y in(-6.6,6.6):raft(M,-15,y,9,org,5)
    if k=='obrnenec':
        ol=mat((.16,.155,.115),.6,.3,.25,.12,.12,streak=True,col2=(.12,.07,.04));pl=mat((.21,.2,.155),.55,.3,.2,.2,.1);S=hull(74,19,4.2,.15,.36,.72,.95);M.loft(S,ol,mat((.1,.095,.08),.85,0,.2),bt)
        for sg in(-1,1):
            for i in range(9):M.box(-20+i*4.6,sg*9.5,.6,4.3,1.1,3.9,pl,.2)
        M.box(-1,0,4.2,34,14.5,3.4,pl,.6,.9);turret(M,22,5,1.25,pl,dk,2);turret(M,-25,4.9,1.25,pl,dk,2,-1);turret(M,11,8.4,.95,pl,dk,2)
        M.box(1,0,7.6,8,9,3.6,pl,.5,.85);windows(M,1.6,0,9.9,7.2,8.2,gl);funnel(M,-7,7.4,2.1,7,ol,dk,1.2);mast(M,1,11,9,ol)
        for x in(-13,-4,5):
            for sg in(-1,1):M.box(x,sg*6.3,7.4,2.6,2,1.6,pl);M.bar((x,sg*6.6,8.3),(x+1,sg*9.6,8.7),.24,dk)
        for i in range(8):
            for sg in(-1,1):M.cyl(-14+i*3.6,sg*5,7.6,.28,.3,dk,n=8)
    if k=='torpedo':
        bl=mat((.2,.27,.33),.5,.2,.14,.12,.05,streak=True);ll=mat((.33,.41,.47),.5,.1,.12,.2,.04,streak=True);S=hull(70,12.5,4.2,.6,.5,.7,.72);M.loft(S,bl,deckg,bt);rails(M,S,ll)
        turret(M,23,6,.8,ll,dk,2);turret(M,15,6.4,.8,ll,dk,2);turret(M,-26,5,.8,ll,dk,2,-1)
        M.box(5,0,4.3,11,9,4.6,ll,.4,.93);M.box(5.5,0,8.9,7,8,2.8,ll,.4,.88);windows(M,5.8,0,10,7,7.6,gl);mast(M,1.5,9,11,ll,4)
        M.box(-7,0,4.3,15,7,2.4,ll,.4,.95);funnel(M,-3.5,6.5,1.7,5,ll,dk,1.7);funnel(M,-11,6.5,1.7,4.4,ll,dk,1.7)
        for x in(-17.5,):
            for i in range(4):M.cyl(x-3.5,(i-1.5)*1.35,5.6,.6,8,mat((.45,.47,.47),.4,.3),axis='x',n=12);
            M.cyl(x,0,4.2,2.2,1.2,ll)
        for y in(-4.3,4.3):raft(M,-8,y,5.4,org);M.bar((-1,y,6),(1.5,y*1.35,7),.2,dk)
    if k=='letadlo':
        S=hull(116,22,8,.05,.34,.86,.7);M.loft(S,g,g,bt);fd=mat((.1,.108,.112),.85,0,.18,.1,.08)
        P=[(-57,-12),(-20,-13.5),(8,-13.5),(26,-10),(57,-7),(57,8),(20,12),(-12,14.5),(-38,14.5),(-57,11)]
        me=bpy.data.meshes.new('fd');n=len(P);me.from_pydata([(x,y,8.6)for x,y in P]+[(x,y,10)for x,y in P],[],[tuple(range(n))[::-1],tuple(range(n,2*n))]+[(i,(i+1)%n,n+(i+1)%n,n+i)for i in range(n)]);M.add(me,fd,.3)
        wl=mat((.75,.75,.7),.8,0,.12);yl=mat((.7,.5,.06),.8)
        for i in range(12):M.box(-50+i*8.6,3-i*.12,10,5,.6,.06,wl,0)
        for y in(-3.5,9):M.bar((-55,y,10.02),(52,y-3 if y>0 else y,10.02),.17,wl,4)
        for x in(-34,-31,-28,-25):M.bar((x,-3.5,10.05),(x,9,10.05),.1,dk,4)
        for x,y in((34,-5),(-16,-10.5)):M.box(x,y,10,8,6,.07,mat((.16,.17,.17),.8),0)
        M.box(2,-10.4,10,15,4.4,5,lg,.4,.96);M.box(4,-10.4,15,8,4.2,3,lg,.3,.93);windows(M,4,-10.4,16.2,8,4.3,gl);M.box(-1.5,-10.4,15,4,3.4,3.4,dk,.3,.9)
        M.bar((3,-10.4,18),(3,-10.4,27),.3,lg);M.box(3,-10.4,22,.6,5,1.6,lg,.1);M.ball(6,-10.4,19.4,1.3,1.3,1.3,wt);M.bar((3,-12.6,21),(3,-8,21),.15,lg)
        jt=mat((.42,.46,.49),.45,.1,.1,.4)
        for x,y,r in((-48,-7.5,.5),(-41,-7.5,.5),(-34,-8,.5),(-27,-8.6,.5),(18,-8,.6),(25,-7,.6),(-46,10,-.5),(44,1.3,0),(-8,11.5,-.5)):
            e=bpy.data.objects.new('j',None);M.sc.collection.objects.link(e);e.parent=M.root;e.location=(x,y,10.9);e.rotation_euler.z=r
            for vv in([(3.9,0),(1.2,.55),(-2.6,.6),(-2.6,-.6),(1.2,-.55)],[(1.1,0),(-1,2.9),(-1.8,2.9),(-1.6,0),(-1.8,-2.9),(-1,-2.9)],[(-1.9,0),(-2.9,1.4),(-3.4,1.4),(-3,0),(-3.4,-1.4),(-2.9,-1.4)]):
                nn=len(vv);me=bpy.data.meshes.new('q');me.from_pydata([(a,b,0)for a,b in vv]+[(a,b,.45)for a,b in vv],[],[tuple(range(nn))[::-1],tuple(range(nn,2*nn))]+[(i,(i+1)%nn,nn+(i+1)%nn,nn+i)for i in range(nn)]);M.add(me,jt,par=e)
            o=M.ball(1.4,0,.5,1,.35,.4,gl);o.parent=e
            for sg in(-.5,.5):o=M.box(-2.3,sg,.3,1.3,.12,1.4,jt,0);o.parent=e
    if k=='bitva':
        S=hull(126,25,6,.5,.5,.66,.8);tk=mat((.33,.235,.14),.75,0,.2,.25,.1);M.loft(S,g,tk,bt);rails(M,S,lg)
        turret(M,34,8.2,1.65,lg,dk,3,1,8.5);turret(M,20,10,1.65,lg,dk,3,1,8.5);turret(M,-37,7.2,1.65,lg,dk,3,-1,8.5)
        M.cyl(20,0,6,5,3.6,lg,n=28);M.box(-6,0,6,42,15.5,4,lg,.5,.96);M.box(5,0,10,16,12,4,lg,.5,.92);M.box(6,0,14,9,9,5,lg,.4,.88);windows(M,6.4,0,16.8,8.8,8.6,gl);M.box(5.5,0,19,6,6.4,4,lg,.4,.85);windows(M,5.7,0,21,5.9,6,gl);M.box(5.5,0,23,2,9,1.4,lg,.2);mast(M,3.5,23,10,lg,4)
        funnel(M,-4,10,2.7,9,lg,dk,1.5);funnel(M,-14,10,2.7,8,lg,dk,1.5);M.box(-22,0,10,7,8,5,lg,.4,.9);mast(M,-21,15,10,lg,3.4);M.box(-22,0,15,2,7,1.3,lg,.2)
        for x in(-20,-11,-2,7):
            for sg in(-1,1):
                M.box(x,sg*9.4,6.2,4,3.2,2.2,lg,.5,.8)
                for q in(-.5,.5):M.bar((x+q,sg*10.4,7.6),(x+q+1.2,sg*14.2,8.6),.24,dk)
        for x in(-52,-47,46):
            for y in(-3,3):M.cyl(x,y*(1 if x<0 else .8),6.2,1.2,1.1,lg);M.bar((x,y,7.4),(x+2,y,8.4),.16,dk)
        for y in(-6.6,6.6):raft(M,-9,y,10,org);raft(M,-14,y,10,org)
        M.box(-57,0,6,3,1,3.4,lg);M.bar((-60,0,6),(-61.5,0,12),.12,wt)
LEN=dict(sabot=34,raft=14,clun=30,plachta=42,korveta=56,ponorka=54,oprav=58,obrnenec=74,torpedo=70,atom=86,letadlo=116,bitva=126)
