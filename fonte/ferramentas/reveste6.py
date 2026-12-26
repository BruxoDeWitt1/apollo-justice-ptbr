"""troca letreiros mantendo brilho, contorno e textura do original: aprende cor/alfa em funcao da distancia a letra"""
from pinta import *
import glob
def abre6(n): f=[p for p in P.glob('*'+n+'*.png')]; f=sorted(f,key=lambda p:('gs6' not in p.name,len(p.name)))[0]; return f.stem,np.array(Image.open(f).convert('RGBA')).astype(float)
def nucleo(q,thr,claro=True,fecha=2):
    L=lum(q); m=(q[...,3]>200)&((L>thr) if claro else (L<thr)); m=nd.binary_closing(np.pad(m,8),iterations=fecha)[8:-8,8:-8] if fecha else m; lb,n=nd.label(m)
    if n: s=nd.sum(m,lb,range(1,n+1)); m=np.isin(lb,1+np.flatnonzero(s>=max(30,s.max()*.02)))
    return m
def lut(q,m,R):
    """media RGBA por distancia assinada (-3..R) da borda da letra"""
    d=np.where(m,-nd.distance_transform_edt(m)+.5,nd.distance_transform_edt(~m)-.5); T=np.zeros((R+4,4))
    for i in range(-3,R+1):
        k=(np.round(d)==i)
        if k.any(): w=q[k][:,3:]+1e-3; T[i+3,:3]=(q[k][:,:3]*w).sum(0)/w.sum(); T[i+3,3]=q[k][:,3].mean()
        else: T[i+3]=T[i+2]
    return T
def aplica(sh,M,T,dentro=None,seed=1,sig=1.):
    """M: mascara suave nova; devolve RGBA"""
    m=M>.5; f=nd.gaussian_filter(M,.6); d=np.where(m,-nd.distance_transform_edt(m)+.5,nd.distance_transform_edt(~m)-.5); d=np.where(np.abs(d)<1.5,(.5-f)*2,d); R=len(T)-4; x=np.clip(d,-3,R)+3
    o=np.stack([np.interp(x,range(len(T)),T[:,c]) for c in range(4)],-1); o[...,3]*=np.clip(R-d,0,1)
    if dentro is not None and len(dentro):
        c=dentro[np.argsort(lum(dentro[None])[0])]; g=nd.gaussian_filter(np.random.RandomState(seed).rand(*sh[:2]),sig); k=d<-1.5; r=np.argsort(np.argsort(g[k])); o[k]=c[(r*len(c)//max(1,k.sum()))]
    return o
def rugosa(M,amp=2.,sig=3.,seed=2):
    r=np.random.RandomState(seed); a=[nd.gaussian_filter(r.randn(*M.shape),sig) for _ in(0,1)]; a=[v/v.std()*amp for v in a]; Y,X=np.mgrid[:M.shape[0],:M.shape[1]]; return nd.map_coordinates(M,[Y+a[0],X+a[1]],order=1)
def bloco(linhas,caixa_,fonte,entre=.16,vao=.28,wx=1.,traco=0.,alin=None,maxcap=None):
    """linhas: lista de listas (texto,tamanho); devolve mascara na caixa (x0,y0,x1,y1), centrada"""
    x0,y0,x1,y1=caixa_; W_,H_=x1-x0,y1-y0; Tm=200; L=[]
    for ln in linhas:
        ln=[(ln,1)] if isinstance(ln,str) else ln; x=0; it=[]
        for t,s in ln:
            f=ImageFont.truetype(str(fonte),int(Tm*s)); it.append((x,t,f,s)); x+=f.getlength(t)+vao*Tm*(s+.3)*.6
        b=[f.getbbox(t,anchor='ls') for _,t,f,_ in it]; L.append((it,x-vao*Tm*(it[-1][3]+.3)*.6,min(v[1] for v in b),max(v[3] for v in b)))
    hs=[-a for _,_,a,_ in L]; yb=[]; y=0
    for i,(it,w,a,d) in enumerate(L): y+=-a if i==0 else L[i-1][3]*.55-a+entre*Tm; yb.append(y)
    TW=max(w for _,w,_,_ in L); TH=yb[-1]+L[-1][3]; m=Image.new('L',(int(TW)+80,int(TH)+80)); dr=ImageDraw.Draw(m)
    for i,((it,w,a,d),y) in enumerate(zip(L,yb)):
        o=(TW-w)/2 if alin is None else alin[i]*(TW-w)
        for x,t,f,s in it: dr.text((40+o+x,40+y),t,font=f,fill=255,anchor='ls',stroke_width=int(traco*Tm*s))
    m=m.crop(m.getbbox()); k=min(W_/(m.width*wx),H_/m.height); k=min(k,maxcap/(-ImageFont.truetype(str(fonte),Tm).getbbox('H',anchor='ls')[1])) if maxcap else k; m=m.resize((max(1,int(m.width*k*wx)),max(1,int(m.height*k))),Image.LANCZOS)
    return np.array(m)/255.,int(x0+(W_-m.width)/2),int(y0+(H_-m.height)/2)
def troca(a,reg,ls,fonte,thr=200,claro=True,R=40,fecha=2,amp=0.,sig=3.,margem=None,ref=None,extra=None,tex=1.,seed=3,girar=0,**k):
    """apaga reg em a (e nas imagens extra) e escreve ls na caixa das letras originais (margem amplia: dx,dy)"""
    x0,y0,x1,y1=reg; q=a[y0:y1,x0:x1].copy(); m=nucleo(q,thr,claro,fecha); ys,xs=np.nonzero(m); bx=[xs.min(),ys.min(),xs.max()+1,ys.max()+1]
    if margem: bx=[bx[0]-margem[0],bx[1]-margem[1],bx[2]+margem[0],bx[3]+margem[1]]
    bx=[max(4,bx[0]),max(4,bx[1]),min(x1-x0-4,bx[2]),min(y1-y0-4,bx[3])]; M=np.zeros(m.shape); g,X,Y=bloco(ls,bx,fonte,**k)
    if girar: im=Image.fromarray((g*255).astype('uint8')).rotate(girar,expand=True,resample=Image.BICUBIC); s=min((bx[2]-bx[0])/im.width,(bx[3]-bx[1])/im.height,1); im=im.resize((int(im.width*s),int(im.height*s)),Image.LANCZOS); g=np.array(im)/255.; X=(bx[0]+bx[2]-im.width)//2; Y=(bx[1]+bx[3]-im.height)//2
    M[Y:Y+g.shape[0],X:X+g.shape[1]]=g
    if amp: M=rugosa(M,amp,sig,seed)
    for b in [a]+list(extra or []):
        v=b[y0:y1,x0:x1]; din=v[nd.binary_erosion(m,iterations=2)] if b is a else None; T=lut(v,m,R); o=aplica(v.shape,M,T,din,seed,tex); v[...]=o
    return a
