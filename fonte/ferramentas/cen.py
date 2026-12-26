# base para redesenhar cenarios: fundo limpo pelas 7 linguas, tinta que respeita sombra, e copia da placa para outras cenas
import os,cv2
import fundo6
from pathlib import Path
fundo6.LG=Path(__file__).resolve().parent.parent/'ref_nomes'/os.environ.get('LGD','lang5')
from cartazes6 import *
from cartazes6 import limpo as _limpo
from itens6 import apaga,esc,cx,q4,INK,CEN,SEG,IT
def lg(n,l='en'): return np.array(Image.open(next(fundo6.LG.glob(n+'_iml*.'+l+'.png'))).convert('RGBA')).astype(float)
def pol(a,p): return poli(a.shape,p) if len(p)!=4 or not np.isscalar(p[0]) else caixa(a.shape,p)
def comps(m,mn=12):
    lb,n=nd.label(m,np.ones((3,3))); r=[]
    for i,s in enumerate(nd.find_objects(lb),1):
        k=lb[s]==i
        if k.sum()>=mn: r.append((s[1].start,s[0].start,s[1].stop,s[0].stop,k))
    return sorted(r,key=lambda v:v[0])
def pinta_(a,orig,M,nuc,halo=None,tex=0.,cor=None):
    """a=fundo limpo; M=mascara nova; nuc=miolo das letras originais (de onde se aprende a cor)"""
    y,x=np.nonzero(M>.01); R=30; J=(slice(max(0,y.min()-R),y.max()+R),slice(max(0,x.min()-R),x.max()+R)); q=a[J]; m=M[J][...,None]
    C=regride(orig,a,nuc)[J] if cor is None else np.broadcast_to(np.array(cor,float),q[...,:3].shape).copy()
    if tex: g=lum(q); C=np.clip(C+(g-nd.gaussian_filter(g,4))[...,None]*tex,0,255)
    if halo:
        r,co,al=halo; d=nd.distance_transform_edt(M[J]<.5); h=np.clip(1-d/r,0,1)**1.3*al; q[...,:3]=q[...,:3]*(1-h[...,None])+np.array(co,float)*h[...,None]
    q[...,:3]=q[...,:3]*(1-m)+C*m; return a
def casa(o,n,d,cs,cd,escala=1,ver=0,pts=None):
    """leva o que mudou de o->n (atlas/arte) para a cena d; cs/cd=caixas; acha a homografia por pontos em comum. Devolve cena nova"""
    x0,y0,x1,y1=cs; X0,Y0,X1,Y1=cd; g=lambda a:np.clip(lum(a)*(a[...,3]/255)+90*(1-a[...,3]/255),0,255).astype('uint8'); A=g(o[y0:y1,x0:x1]); Bb=g(d[Y0:Y1,X0:X1]); k=escala; A2=cv2.resize(A,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); z=max(1,round(700/max(Bb.shape))); B2=cv2.resize(Bb,None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC)
    if pts: H=cv2.getPerspectiveTransform(np.float32(pts[0]),np.float32(pts[1])); info='pts'
    else:
        s=cv2.SIFT_create(6000,contrastThreshold=.015); ka,da=s.detectAndCompute(A2,None); kb,db=s.detectAndCompute(B2,None); mt=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.8*q.distance]
        pa=np.float32([ka[p.queryIdx].pt for p in mt])/k+[x0,y0]; pb=np.float32([kb[p.trainIdx].pt for p in mt])/z+[X0,Y0]; H,ok=cv2.findHomography(pa,pb,cv2.RANSAC,2.5); info=f'{int(ok.sum())}/{len(mt)}'
    sh=(d.shape[1],d.shape[0]); w=lambda a,f=cv2.INTER_AREA: cv2.warpPerspective(cv2.GaussianBlur(a.astype(np.float32),(0,0),max(.01,.45*(1/max(.05,np.sqrt(abs(np.linalg.det(H[:2,:2]))))-1))) if abs(np.linalg.det(H[:2,:2]))<.6 else a.astype(np.float32),H,sh,flags=cv2.INTER_CUBIC)
    mud=(np.abs(o-n).max(-1)>3).astype(np.float32); y,x=np.nonzero(mud); O2=w(o); N2=w(n); m=cv2.warpPerspective(cv2.dilate(mud,np.ones((5,5))),H,sh)>.05; m[:Y0]=m[Y1:]=0; m[:,:X0]=m[:,X1:]=0
    v=cv2.warpPerspective((o[...,3]>200).astype(np.float32),H,sh)>.9; viz=nd.binary_dilation(m,iterations=6)&v; D=d[...,:3]; G=np.zeros((2,3))
    use=viz.copy()
    for _ in range(4):
        for c in range(3): p=np.polyfit(O2[...,c][use],D[...,c][use],1) if O2[...,c][use].std()>3 else [1,(D[...,c]-O2[...,c])[use].mean()]; G[:,c]=p
        e=np.abs(O2[...,:3]*G[0]+G[1]-D).max(-1); use=viz&(e<max(18,np.percentile(e[viz],70)))
    P_=O2[...,:3]*G[0]+G[1]; e=nd.gaussian_filter(np.abs(P_-D).max(-1),1.2); r=d.copy(); a_=nd.gaussian_filter(m.astype(float),.7); oc=np.clip((60-e)/20,0,1) if ver>=0 else 1; al=(a_*oc)[...,None]
    r[...,:3]=np.clip(D+al*(N2[...,:3]-O2[...,:3])*G[0],0,255); print('casa',info,'erro %.1f'%e[m].mean(),'ganho',G[0].round(2),'coberto %.2f'%float((oc<.5)[m].mean()) if ver>=0 else ''); return r,H
def limpo(n,reg,tinta,dil=5,a=None,langs=None,pad=2):
    """fundo sem letras: mediana dos gradientes das linguas sem tinta em cada ponto + Poisson (sem emendas)"""
    N=nm(n); a=abre(N) if a is None else a.copy(); ls,A=pilha(base(N)); y,x=np.nonzero(reg); J=(slice(max(0,y.min()-pad),min(a.shape[0],y.max()+pad+1)),slice(max(0,x.min()-pad),min(a.shape[1],x.max()+pad+1))); K=np.ones((3,3))
    V=[];T=[]; vis=[]
    for i,l in enumerate(ls):
        if langs and l not in langs: continue
        v=A[i][J].astype(float)
        if any(np.abs(v-w).max()<3 for w in vis): continue
        vis.append(v); V.append(v[...,:3]); T.append(nd.binary_dilation(tinta(v)&reg[J],K,dil))
    V=np.stack(V); T=np.stack(T); r=reg[J].copy(); r[0]=r[-1]=0; r[:,0]=r[:,-1]=0
    # so mexe onde a imagem inglesa tem tinta (ou perto)
    q=a[J]; e=nd.binary_dilation(tinta(q)&reg[J],K,dil+1)&r; al=q[...,3]
    if not e.any(): return a
    import warnings
    def med(ax):
        g=np.diff(V,axis=ax+1); b=np.logical_or(*( (T[:,1:],T[:,:-1]) if ax==0 else (T[:,:,1:],T[:,:,:-1]) )); g=np.where(b[...,None],np.nan,g)
        with warnings.catch_warnings(): warnings.simplefilter('ignore'); m=np.nanmedian(g,0)
        return np.nan_to_num(m)
    gy,gx=med(0),med(1); ys,xs=np.nonzero(e); idx=-np.ones(e.shape,int); idx[ys,xs]=range(len(ys)); I=[];C=[];VV=[]; b=np.zeros((len(ys),3)); g=np.zeros(len(ys)); op=al>0
    for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
        Y,X=ys+dy,xs+dx; G=gx[ys,np.minimum(xs,X)] if dx else gy[np.minimum(ys,Y),xs]; s=-(dx+dy); ok=op[Y,X]; g+=ok; b+=np.where(ok[:,None],G*s,0); j=idx[Y,X]; d=(j>=0)&ok; k=np.flatnonzero(d); I+=[k];C+=[j[k]];VV+=[-np.ones(len(k))]; f=np.flatnonzero((j<0)&ok); np.add.at(b,f,q[Y[f],X[f],:3])
    g=np.maximum(g,1e-6); n_=len(ys); M=sp.csc_matrix((np.concatenate(VV+[g]),(np.concatenate(I+[np.arange(n_)]),np.concatenate(C+[np.arange(n_)]))),shape=(n_,n_)); from scipy.sparse.linalg import splu; lu=splu(M,permc_spec='MMD_AT_PLUS_A'); sol=np.stack([lu.solve(b[:,c]) for c in range(3)],1); q[ys,xs,:3]=np.clip(sol,0,255); return a
PRE=[]
def guarda(a,J=None):
    """antes de pintar: lembra o fundo limpo, para levar so as letras novas a outras cenas"""
    J=J or (slice(0,a.shape[0]),slice(0,a.shape[1])); PRE.append((J,a[J].copy()))
_pp=pinta_
def pinta_(a,orig,M,nuc,halo=None,tex=0.,cor=None):
    y,x=np.nonzero(M>.01); R=30; guarda(a,(slice(max(0,y.min()-R),y.max()+R),slice(max(0,x.min()-R),x.max()+R))); return _pp(a,orig,M,nuc,halo,tex,cor)
CL=B/'ref_nomes/limpos'; CL.mkdir(exist_ok=True)
def sal(n,a):
    c=a.copy()
    for J,q in reversed(PRE): c[J]=q
    PRE.clear(); Image.fromarray(np.clip(c+.5,0,255).astype('uint8')).save(CL/f'{nm(n)}.png'); salva(nm(n),a)
def ab(n): return np.array(Image.open(SAI/f'{nm(n)}.png').convert('RGBA')).astype(float)
def cl(n): return np.array(Image.open(CL/f'{nm(n)}.png').convert('RGBA')).astype(float)
def acha(o,d,cs,cd,escs,ecc=True):
    """posicao de um pedaco do atlas na cena: busca por escala + refino afim"""
    x0,y0,x1,y1=cs; X0,Y0,X1,Y1=cd; g=lambda a:np.where(a[...,3]>200,lum(a),90).astype(np.float32); A=g(o[y0:y1,x0:x1]); al=(o[y0:y1,x0:x1,3]>200).astype(np.float32); D=g(d[Y0:Y1,X0:X1]); D=cv2.resize(D,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); best=(-9,)
    for s in escs:
        for r in ((1,) if ecc!='aspecto' else (.94,.97,1,1.03,1.06)):
            z=(max(4,round(A.shape[1]*s*2)),max(4,round(A.shape[0]*s*2*r)))
            if z[0]>D.shape[1] or z[1]>D.shape[0]: continue
            t=cv2.resize(A,z,interpolation=cv2.INTER_AREA); m=(cv2.resize(al,z,interpolation=cv2.INTER_AREA)>.9).astype(np.float32); R=np.nan_to_num(cv2.matchTemplate(D,t,cv2.TM_CCOEFF_NORMED,mask=m),nan=-1,posinf=-1,neginf=-1); R[R>1.01]=-1; _,v,_,p=cv2.minMaxLoc(R)
            if v>best[0]: best=(v,s,z,p)
    v,s,z,p=best; sx,sy=z[0]/A.shape[1],z[1]/A.shape[0]; Hh=np.float32([[sx,0,p[0]+(sx-1)/2],[0,sy,p[1]+(sy-1)/2]]); cc=0
    if ecc is True:
        try:
            inv=cv2.invertAffineTransform(Hh); src=cv2.GaussianBlur(A,(0,0),max(.3,.4/sx)); mk=np.zeros(D.shape,np.uint8); mk[p[1]:p[1]+z[1],p[0]:p[0]+z[0]]=255*(cv2.resize(al,z)>.9); cc,inv=cv2.findTransformECC(D,src,inv.astype(np.float32),cv2.MOTION_AFFINE,(3,120,1e-6),mk,3); n_=cv2.invertAffineTransform(inv); Hh=n_ if np.abs(n_[:,:2]/sx-np.eye(2)).max()<.15 else Hh
        except cv2.error as e: cc=-1
    # 2x -> 1x com centros de pixel, origem do recorte
    T1=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]]); T2=np.array([[.5,0,-.25+X0],[0,.5,-.25+Y0],[0,0,1.]]); H=T2@np.vstack([Hh,[0,0,1]])@T1; print('acha %.3f esc %.3f ecc %.3f'%(v,s,cc),'pos',(H@[x0,y0,1])[:2].round(1)); return H
def leva(n,itens,a=None,ocmin=110):
    """itens=[(o,limpo,novo,H,tinta,dil)]: limpa a cena n pelas linguas dela e poe so as letras novas"""
    d=en(n) if a is None else a; D0=d.copy(); sh=(d.shape[1],d.shape[0]); W_=[]; 
    for o,c,nv,H,t,dil,*bx in itens:
        if bx: k_=np.zeros(o.shape[:2],bool); k_[bx[0][1]:bx[0][3],bx[0][0]:bx[0][2]]=1; o=np.where(k_[...,None],o,0); c=np.where(k_[...,None],c,0); nv=np.where(k_[...,None],nv,0)
        k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),max(.05,.42*(1/k-1))) if k<.95 else v.astype(np.float32),H,sh,flags=cv2.INTER_CUBIC if k>.5 else cv2.INTER_LINEAR)
        ch=((np.abs(o-c).max(-1)>4)|(np.abs(nv-c).max(-1)>4)).astype(np.float32); reg=cv2.warpPerspective(cv2.GaussianBlur(ch,(0,0),1/k),H,sh)>.04; O2,C2,N2=w(o)[...,:3],w(c)[...,:3],w(nv)[...,:3]; v=cv2.warpPerspective((o[...,3]>200).astype(np.float32),H,sh)>.9
        viz=nd.binary_dilation(reg,iterations=5)&v; G=np.zeros((2,3)); use=viz.copy()
        for _ in range(4):
            for q in range(3): G[:,q]=np.polyfit(O2[...,q][use],D0[...,q][use],1) if O2[...,q][use].std()>3 else [1,(D0[...,q]-O2[...,q])[use].mean()]
            e=np.abs(O2*G[0]+G[1]-D0[...,:3]).max(-1); use=viz&(e<max(18,np.percentile(e[viz],70)))
        e=nd.gaussian_filter(np.abs(O2*G[0]+G[1]-D0[...,:3]).max(-1),1.3); oc=nd.binary_opening(e>58,iterations=2); lb,k_=nd.label(oc); oc=np.isin(lb,1+np.flatnonzero(nd.sum(oc,lb,range(1,k_+1))>=ocmin)) if k_ else oc; reg&=~oc
        d=limpo(n,reg&(D0[...,3]>0),t,dil,a=d); f=nd.gaussian_filter((~nd.binary_dilation(oc)).astype(float),.6)[...,None]; d[...,:3]=np.clip(d[...,:3]+f*(N2-C2)*G[0],0,255); print('leva ganho',G[0].round(2),'erro %.1f'%e[reg].mean(),'oculto %.2f'%(oc&viz).mean())
    return d
def pontos(A,B_,o=None,d=None,cs=None):
    """afim por pontos marcados (atlas -> cena), com refino ECC opcional na caixa cs do atlas"""
    X=np.c_[np.array(A,float),np.ones(len(A))]; M=np.linalg.lstsq(X,np.array(B_,float),rcond=None)[0]; r=np.abs(X@M-B_).max(); H=np.vstack([M.T,[0,0,1]]); cc=0
    if o is not None:
        g=lambda a:np.where(a[...,3]>200,lum(a),90).astype(np.float32); k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); src=cv2.GaussianBlur(g(o),(0,0),.42/k); m=np.zeros(o.shape[:2],np.float32); x0,y0,x1,y1=cs; m[y0:y1,x0:x1]=1; m=(cv2.warpPerspective(m,H,(d.shape[1],d.shape[0]))>.9).astype(np.uint8)*255
        try:
            cc,I=cv2.findTransformECC(g(d),src,np.linalg.inv(H)[:2].astype(np.float32),cv2.MOTION_AFFINE,(3,200,1e-6),m,3); H2=np.linalg.inv(np.vstack([I,[0,0,1]])); q=np.array([[x0,y0,1],[x1,y1,1]]).T; mv=np.abs((H2@q-H@q)[:2]).max(); H=H2 if mv<5 else H; r=(r,mv)
        except cv2.error: cc=-1
    print('pontos residuo',r,'ecc %.3f'%cc); return H
def cartao(t,fonte,esp=0,traco=0):
    """texto recortado do alto da maiuscula ate a base, com sobra (para usar em quad com 'bordo')"""
    m,x0,b,cap,w=texto(t,fonte,esp,traco); return m,(x0,b-cap,x0+w,b)
def emquad(sh,t,fonte,Q,esp=0,traco=0):
    """caixa das maiusculas do texto levada ao quadrilatero Q (se,sd,id,ie); acentos e descidas seguem a mesma perspectiva"""
    m,(x0,y0,x1,y1)=cartao(t,fonte,esp,traco); H=homog([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],Q)
    def fn(X,Y):
        z=H[2,0]*X+H[2,1]*Y+1; return (H[0,0]*X+H[0,1]*Y+H[0,2])/z,(H[1,0]*X+H[1,1]*Y+H[1,2])/z
    return deforma(m,fn,sh)
def borda(M,r,s=1.): return np.clip(r-nd.distance_transform_edt(M<.5)+.5,0,1) if s else 0
def sift(o,d,cs=None,viz=2.5):
    g=lambda a:np.where(a[...,3]>128,lum(a),110).astype('uint8'); s=cv2.SIFT_create(5000,contrastThreshold=.02); m=None
    if cs: m=np.zeros(o.shape[:2],np.uint8); m[cs[1]:cs[3],cs[0]:cs[2]]=255
    f=2 if max(d.shape)<700 else 1; D=cv2.resize(g(d),None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC); ka,da=s.detectAndCompute(g(o),m); kb,db=s.detectAndCompute(D,None); mt=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.78*q.distance]
    H,ok=cv2.findHomography(np.float32([ka[p.queryIdx].pt for p in mt]),(np.float32([kb[p.trainIdx].pt for p in mt])+.5)/f-.5,cv2.RANSAC,viz); print('sift',int(ok.sum()),len(mt)); return H
def cobre(d,o,n,H,box=None,ocmin=110,oc_=True,folga=2,reg=None,gmax=None):
    """troca na cena d a area que mudou de o para n pela propria arte n, com ajuste de cor (bom quando o fundo e liso)"""
    d=d.copy(); sh=(d.shape[1],d.shape[0]); k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); s=max(.05,.42*(1/k-1)); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),s) if k<.95 else v.astype(np.float32),H,sh,flags=cv2.INTER_CUBIC if k>.5 else cv2.INTER_LINEAR)
    ch=(np.abs(o-n).max(-1)>4).astype(np.float32) if reg is None else reg.astype(np.float32)
    if box: z=np.zeros_like(ch); z[box[1]:box[3],box[0]:box[2]]=1; ch*=z
    r=nd.binary_dilation(cv2.warpPerspective(cv2.GaussianBlur(ch,(0,0),1/k),H,sh)>.08,iterations=folga); O2,N2=w(o)[...,:3],w(n)[...,:3]; v=cv2.warpPerspective((o[...,3]>200).astype(np.float32),H,sh)>.95; viz=nd.binary_dilation(r,iterations=6)&v&(d[...,3]>200); G=np.zeros((2,3)); use=viz.copy()
    for _ in range(5):
        for q in range(3): G[:,q]=np.polyfit(O2[...,q][use],d[...,q][use],1) if O2[...,q][use].std()>3 else [1,(d[...,q]-O2[...,q])[use].mean()]
        e=np.abs(O2*G[0]+G[1]-d[...,:3]).max(-1); use=viz&(e<max(12,np.percentile(e[viz],75)))
    e=nd.gaussian_filter(e,1.3); oc=nd.binary_opening(e>58,iterations=2) if oc_ else e<0; lb,k_=nd.label(oc); oc=np.isin(lb,1+np.flatnonzero(nd.sum(oc,lb,range(1,k_+1))>=ocmin)) if k_ else oc
    m=nd.gaussian_filter((r&v&~nd.binary_dilation(oc)).astype(float),.8)[...,None]; d[...,:3]=np.clip(d[...,:3]*(1-m)+(N2*G[0]+G[1])*m,0,255); print('cobre ganho',G[0].round(2),G[1].round(),'erro %.1f'%e[r&v].mean(),'oculto %.2f'%(oc&viz).mean()); return d
def faixa(sh,t,fonte,X,topo,base_,esp=0,traco=0,cis=0):
    """texto entre duas curvas: X=(x0,x1); topo/base_=[(x,y)...] (parabola ou reta pelos pontos)"""
    m,(a0,b0,a1,b1)=cartao(t,fonte,esp,traco); f=np.poly1d(np.polyfit(*zip(*topo),min(2,len(topo)-1))); g=np.poly1d(np.polyfit(*zip(*base_),min(2,len(base_)-1)))
    def fn(x,y):
        v=(y-f(x))/(g(x)-f(x)); u=(x-cis*(v-.5)-X[0])/(X[1]-X[0]); return a0+u*(a1-a0),b0+v*(b1-b0)
    return deforma(m,fn,sh)
