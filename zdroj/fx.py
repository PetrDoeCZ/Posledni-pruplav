import numpy as np;from PIL import Image;from scipy.ndimage import gaussian_filter,map_coordinates
R=np.random.default_rng(5)
def fbm(n,sc,o=5):
    z=np.zeros((n,n));a=1
    for k in range(o):g=gaussian_filter(R.normal(size=(n,n)),max(.5,sc/2**k),mode='wrap');z+=a*g/g.std();a*=.55
    return z/z.std()
S=160;yy,xx=np.mgrid[0:S,0:S];X=(xx-S/2)/(S/2);Y=(yy-S/2)/(S/2);sm=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
nx,ny,nz=fbm(S,18),fbm(S,18),fbm(S,7);n2=fbm(S,2.5,3)
def flip(water):
    n=150 if water else 80;ang=np.arange(n)*2.39996+R.normal(0,.2,n);sp=np.sqrt(np.arange(n)/n)*(.66 if water else .52)*R.uniform(.75,1.15,n);r0=R.uniform(.07,.17,n) if water else R.uniform(.1,.24,n)*(1.15-.6*np.arange(n)/n);z0=R.uniform(0,.2,n);A=Image.new('RGBA',(S*4,S*4))
    for f in range(16):
        t=(f+.5)/16;ex=1-np.exp(-5.5*t);h=np.full((S,S),-1.);wx=X+nx*.045*(.6+t);wy=Y+ny*.045*(.6+t)
        for i in range(n):
            cx=np.cos(ang[i])*sp[i]*ex+.14*t;cy=np.sin(ang[i])*sp[i]*ex-.12*t;r=r0[i]*(.55+.95*t**.6);d=r*r-(wx-cx)**2-(wy-cy)**2;h=np.maximum(h,np.where(d>0,np.sqrt(np.maximum(d,0))+z0[i]*ex,-1))
        g=np.where(h>-1,h,0)+nz*.022;g=gaussian_filter(g+n2*.012,1.3);gy,gx=np.gradient(g*S/2);nn=np.sqrt(gx**2+gy**2+1);lit=np.clip((-gx*-.68*-1*-1+gy*.3+.75)/nn,0,1)
        lit=np.clip((gx*.62+gy*.25+.8)/nn,0,1.2)
        er=(.09 if water else .02)+.4*max(0,t-.3)**1.3;al=sm(er,er+.2+.22*t,np.where(h>-1,h,0)+nz*.05*(1+2*t))*(h>-1)*(1-sm(.62,1,np.full_like(X,t)))
        if water:
            c=(.62+.42*lit)[...,None]*np.array([.93,.985,1.]);al*=(.8-.55*t)
        else:
            T=np.clip(1.55-3.0*t+nz*.17+(g-.2)*1.1,0,1.5);sk=(.10+.34*lit+.12*t)[...,None]*np.array([1,.96,.92]);fire=np.stack([np.clip(T*1.9,0,1),np.clip(T*1.35-.32,0,1),np.clip(T*1.2-.75,0,1)],-1);m=sm(.12,.55,T)[...,None];c=sk*(1-m)+fire*m
        im=Image.fromarray((np.clip(np.dstack([c,al]),0,1)*255).astype('u1'));A.paste(im,(f%4*S,f//4*S))
    return A
flip(0).save('o/fx_boom.png');flip(1).save('o/fx_splash.png')
# pěna: 4 varianty; kouř: 4 varianty
W=Image.new('RGBA',(96*8,96))
for v in range(8):
    n=96;y,x=np.mgrid[0:n,0:n]/(n/2)-1;r=np.hypot(x,y);a,b=fbm(n,14),fbm(n,5)
    if v<4:al=sm(.88,.2,r+np.abs(a)*.12)*sm(-.1,.75,1-np.abs(b)*1.25+.25*(1-r))*.95;c=np.ones((n,n,3))*[.93,.98,.98]
    else:al=sm(.85,.05,r+np.abs(a)*.12)*(.75+.1*b);c=np.repeat((.75+.1*a-.25*x)[...,None],3,2)
    W.paste(Image.fromarray((np.clip(np.dstack([c,al]),0,1)*255).astype('u1')),(v*96,0))
W.save('o/fx_foam.png')
P=Image.new('RGB',(960,640),(40,90,100))
for i,n in enumerate(('boom','splash')):q=Image.open(f'o/fx_{n}.png');P.paste(q.resize((480,480)),(i*480,0),q.resize((480,480)))
P.paste(W,(0,510),W);P.save('fx.png')
