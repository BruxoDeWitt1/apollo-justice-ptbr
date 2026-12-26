# apagadores para placas lisas: liso() = superficie simples; pintura() = superficie com objetos na frente (so mexe na mistura placa<->tinta)
from fundo7 import *
def regiao(sh,reg): return caixa(sh,reg) if isinstance(reg,tuple) else pol(np.zeros(sh),reg)
def normal(a,bom,alvo,s):
    """preenche alvo com a media suave dos pixels bons (vai abrindo o raio)"""
    if not alvo.any(): return
    y,x=np.nonzero(alvo); m=int(s*8)+4; J=(slice(max(0,y.min()-m),y.max()+m),slice(max(0,x.min()-m),x.max()+m)); b=bom[J].astype(float); v=a[J][...,:3].astype(float); r=np.zeros_like(v); falta=np.ones(b.shape,bool)
    for k in (s,s*2,s*4,s*9):
        w=nd.gaussian_filter(b,k); ok=falta&(w>.02); r[ok]=(np.stack([nd.gaussian_filter(v[...,c]*b,k) for c in range(3)],-1)/np.maximum(w,1e-9)[...,None])[ok]; falta&=~ok
    t=(alvo[J]&~falta).astype(float)[...,None]; a[J][...,:3]=v*(1-t)+r*t
def liso(a,reg,tinta,dil=3,s=3):
    R=regiao(a.shape,reg); y,x=np.nonzero(R); J=(slice(max(0,y.min()-20),y.max()+21),slice(max(0,x.min()-20),x.max()+21)); R=R[J]; b=a[J]
    T=nd.binary_dilation(tinta(b[...,:3].astype(float))&R,iterations=dil)&R; normal(b,R&~T,T,s)
def pintura(a,reg,sup,tin,tol=22,ini=.12,s=3,dil=1,forca=False):
    """devolve a mascara (0..1) da superficie visivel; apaga a tinta dela"""
    R=regiao(a.shape,reg); v=a[...,:3].astype(float); s0=np.array(sup,float); d=np.array(tin,float)-s0; t=((v-s0)@d)/(d@d); r=np.abs(v-s0-np.clip(t,-.3,1.15)[...,None]*d).max(-1)
    vis=(r<tol)&R&(t>-.5); vis=nd.binary_opening(nd.binary_closing(vis,iterations=2),iterations=1)&R; vis=R if forca else vis; T=nd.binary_dilation(vis&(t>ini),iterations=dil)&vis; normal(a,vis&~T,T,s); return vis
def mista(vs): return np.clip(nd.gaussian_filter(np.maximum.reduce([v.astype(float) for v in vs]),.6),0,1)
def grupo(n,reg,lim=14):
    """linguas cuja arte e igual a inglesa na regiao (mediana da diferenca)"""
    ls,A=pilha(base(nm(n))); R=regiao(A[0].shape,reg); y,x=np.nonzero(R); J=(slice(y.min(),y.max()+1),slice(x.min(),x.max()+1)); e=en(n)[J][...,:3].astype(float); r=[]
    for l,v in zip(ls,A):
        d=np.percentile(np.abs(v[J][...,:3].astype(float)-e).max(-1)[R[J]],40); r.append((l,round(float(d),1)))
    return r,[(l,v) for (l,v),(_,d) in zip(zip(ls,A),r) if d<lim],J,R
def escuro(a,n,reg,langs=None,claro=True,q=0,vert=0):
    """letras claras: fica o pixel mais escuro entre as linguas (claro=False: o mais claro)"""
    r,G,J,R=grupo(n,reg); G=[(l,v) for l,v in G if not langs or l in langs]; print(n,r,[l for l,_ in G]); V=np.stack([a[J][...,:3].astype(float)]+[v[J][...,:3].astype(float) for _,v in G]); L=lum(V); k=np.argsort(L if claro else -L,0)[q]; yy,xx=np.indices(k.shape); f=V[k,yy,xx]; b=a[J]; m=R[J]&(np.abs(f-b[...,:3]).max(-1)>10); m=nd.binary_closing(m,iterations=1)&R[J]; f=np.stack([nd.median_filter(f[...,c],(vert,1)) for c in range(3)],-1) if vert else f; b[...,:3]=np.where(m[...,None],f,b[...,:3])
def desce(sh,t,fonte,Y,dir_,esq,**kw):
    """texto de pe (gira 90 graus, le de cima para baixo) entre duas curvas x=f(y); topo da letra = direita"""
    return faixa((sh[1],sh[0]),t,fonte,Y,dir_,esq,**kw).T
def maioria(a,n,reg,lim=14):
    """mediana entre as linguas: serve onde cada uma escreve num lugar diferente"""
    r,G,J,R=grupo(n,reg,lim); V=np.stack([v[J][...,:3].astype(float) for _,v in G]); f=np.median(V,0); b=a[J]; m=R[J]&(np.abs(f-b[...,:3]).max(-1)>8); b[...,:3]=np.where(m[...,None],f,b[...,:3])
