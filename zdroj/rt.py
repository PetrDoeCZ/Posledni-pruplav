from towers import *
s=reset();s.render.threads_mode='FIXED';s.render.threads=2;catcher(s)
for k in('delo','kulomet','mraz','pumy','mozdir','rail'):
    for l in range(5):
        M=Model(s)
        if l==4:
            if k not in('delo','mraz'):continue
            emplacement(M,k);frame(s,160,160,56,32);n=1
        else:turr(M,k,l);frame(s,176,176,84,16);n=1 if k=='mraz' else 16
        for i in range(n):M.root.rotation_euler.z=-i/16*2*PI;s.render.filepath=f'/home/user/r/o/T{k}{l}_{i:02d}.png';bpy.ops.render.render(write_still=True)
        for q in list(M.root.children):bpy.data.objects.remove(q)
    print('DONE',k,flush=True)
