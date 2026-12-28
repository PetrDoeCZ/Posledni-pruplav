import sys,kit;from ships import *
F=dict(sabot=3,raft=5,clun=3,plachta=2.6,korveta=2.4,ponorka=2.4,oprav=2.4,obrnenec=2.2,torpedo=2.2,atom=2.1,letadlo=1.9,bitva=1.9)
for k in sys.argv[1:]:
    kit._m.clear();s=reset();s.render.threads_mode='FIXED';s.render.threads=2;catcher(s);M=Model(s);build(M,k);c=84 if k=='plachta' else int(LEN[k]*1.35+14);r=round(c*F[k]);frame(s,r,r,c,20)
    for i in range(24):M.root.rotation_euler.z=-i/24*2*PI;s.render.filepath=f'/home/user/r/o/{k}_{i:02d}.png';bpy.ops.render.render(write_still=True)
    print('DONE',k,flush=True)
