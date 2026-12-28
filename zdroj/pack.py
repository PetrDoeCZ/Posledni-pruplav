# Složí vykreslené snímky do atlasů a vloží je do hra.src.html -> index.html
import numpy as np,base64,io,json,os,sys;from PIL import Image
O=sys.argv[1];SRC=sys.argv[2];OUT=sys.argv[3];A={}
def b64(im,fmt='WEBP',**k):b=io.BytesIO();im.save(b,fmt,**k);return f'data:image/{fmt.lower()};base64,'+base64.b64encode(b.getvalue()).decode()
def clean(im):
    a=np.asarray(im.convert('RGBA')).astype(np.int32).copy();a[...,3]=np.clip((a[...,3]-14)*255//241,0,255);return Image.fromarray(a.astype('u1'))
def sheet(fs,cols,**k):
    im=[clean(Image.open(f'{O}/o/{f}.png'))for f in fs];w=im[0].width;S=Image.new('RGBA',(w*cols,w*((len(im)+cols-1)//cols)))
    for i,q in enumerate(im):S.paste(q,(i%cols*w,i//cols*w))
    return b64(S,quality=84,alpha_quality=88,method=4)
for k in'sabot raft clun plachta korveta ponorka oprav obrnenec torpedo atom letadlo bitva'.split():A['s_'+k]=sheet([f'{k}_{i:02d}'for i in range(24)],6)
for k in'delo kulomet pumy mozdir rail'.split():A['t_'+k]=sheet([f'T{k}{l}_{i:02d}'for l in range(4)for i in range(16)],16)
A['t_mraz']=sheet([f'Tmraz{l}_00'for l in range(4)],4);A['base']=sheet(['Tdelo4_00','Tmraz4_00'],2);A['trees']=sheet([f'tree_{i:02d}'for i in range(12)],12)
for n in('boom','splash','foam'):A[n]=b64(Image.open(f'{O}/o/fx_{n}.png'),quality=80,alpha_quality=85)
br=lambda im:Image.fromarray(np.dstack([(np.clip((np.asarray(im.convert('RGB')).astype('f')/255)**.88*1.06,0,1)*255).astype('u1')]+([np.asarray(im)[...,3]] if im.mode=='RGBA' else [])))
for k in('grassA','grassB','sand','bed'):
    a=np.asarray(br(Image.open(f'{O}/o/L{k}.png').convert('RGB'))).astype('f');H,W=720,1280;t=a[:H,:W].copy()  # bezešvá dlaždice: překryv 128 px
    w=np.linspace(0,1,128)[None,:,None];b=a[:,:W].copy();b[:,:128]=a[:,W:W+128]*(1-w)+a[:,:128]*w;w=w.transpose(1,0,2);t=b[:H].copy();t[:128]=b[H:H+128]*(1-w)+b[:128]*w;A[k]=b64(Image.fromarray(t.astype('u1')),quality=78,method=4)
def strip(n,c,**k):
    im=[br(clean(Image.open(f'{O}/o/{n}_{i}.png')))for i in range(c)];w=im[0].width;S=Image.new('RGBA',(w*c,w))
    for i,q in enumerate(im):S.paste(q,(i*w,0))
    return b64(S,quality=82,alpha_quality=85,method=4)
A['outcrop']=strip('outcrop',6);A['boulder']=strip('boulder',10);A['house']=strip('house',5);
# tma v otvoru tunelu: čím hlouběji, tím neprůhlednější
q=np.asarray(clean(Image.open(f'{O}/o/tunnel.png'))).astype('f').copy();n=q.shape[0];U=300/n;yy,xx=np.mgrid[0:n,0:n];gx=(xx+.5)*U-150;gy=45-((yy+.5)*U-150);z=(gy+4.2)/.466
ar=33*np.maximum(0,1-np.minimum(1,np.abs(gx)/54)**2.6)**.5;ins=(gy>-4.2)&(z<ar)&(q[...,:3].max(-1)<215);al=np.clip((gy+4.2)/12,0,1)**.7*250
for i,c in enumerate((4,10,12)):q[...,i]=np.where(ins,c,q[...,i])
q[...,3]=np.where(ins,al,q[...,3]);A['tunnel']=b64(br(Image.fromarray(q.astype('u1'))),quality=88,alpha_quality=92)
A['man']=strip('man',16)
A['s_letoun']=sheet([f'jet_{i:02d}'for i in range(24)],6)
s=open(SRC).read();assert s.count('/*ASSETS*/')==1;s=s.replace('/*ASSETS*/','const ASSETS='+json.dumps(A,indent=0)+';');open(OUT,'w').write(s);print({k:len(v)//1024 for k,v in A.items()},len(s)//1024,'KB')
