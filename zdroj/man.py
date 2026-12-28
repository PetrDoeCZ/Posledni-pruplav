from kit import *
s=reset();catcher(s);M=Model(s);bk=mat((.03,.034,.038),.7,0,.25,.8,.1);sk=mat((.2,.12,.08),.8);pk=mat((.09,.1,.07),.8)
frame(s,72,72,18,40)
for f in range(2):
    for q in list(M.root.children):bpy.data.objects.remove(q)
    g=1 if f else -1
    M.ball(0,0,5.2,.95,1.35,1.9,bk);M.ball(.35,0,7.9,.75,.75,.85,bk);M.ball(.75,0,7.85,.4,.5,.4,sk);M.box(-1.2,0,4.2,1.1,1.8,2.6,pk,.3)
    for y in(-.65,.65):
        d=g*(1 if y>0 else -1);M.bar((0,y,3.8),(1.5*d,y,.4),.5,bk,8);M.bar((.1,y*2.1,6.2),(1.5*-d+.4,y*2.2,4.4),.36,bk,8)
    M.bar((.4,-1.4,5),(2.8,.6,5.3),.22,mat((.05,.05,.05),.4,.5))
    for i in range(8):M.root.rotation_euler.z=-i/8*2*PI;s.render.filepath=f'/home/user/r/o/man_{f*8+i}.png';bpy.ops.render.render(write_still=True)
print('DONE man')
