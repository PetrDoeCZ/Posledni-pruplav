import sys;from flora import *
s=reset();catcher(s);rng=np.random.default_rng(9)
S=[('p',H,R)for H,R in((34,8.5),(38,9.5),(29,8),(41,9),(25,7),(35,10))]+[('b',20,8),('b',17,7),('g',19,7.5),('s',6,4.5),('s',5,5.5),('b',23,9.5)]
C=72;pines=leafmat(PINE);lv=leafmat(LEAF);gd=leafmat(GOLD);bark=mat((.09,.06,.04),.9);white=mat((.4,.39,.36),.8,col2=(.04,.04,.04))
frame(s,C*3,C*3,C,48)
for i,(k,H,R) in enumerate(S):
    M=Model(s)
    if k=='p':o=tris('t',*conifer(rng,H,R),pines,s);M.cyl(0,0,0,.7,H*.8,bark,r2=.2,n=8)
    elif k=='s':o=tris('t',*broad(rng,H,R,2600,.6),lv,s)
    else:o=tris('t',*broad(rng,H,R),lv if k=='b' else gd,s);M.cyl(0,0,0,.6,H*.6,white,r2=.3,n=8)
    s.render.filepath=f'/home/user/r/o/tree_{i:02d}.png';bpy.ops.render.render(write_still=True)
    bpy.data.objects.remove(o)
    for q in list(M.root.children):bpy.data.objects.remove(q)
