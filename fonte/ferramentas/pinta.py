"""Ferramentas para trocar letreiros desenhados: limpa a letra original e desenha a nova."""
import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy import ndimage as nd, sparse as sp
from scipy.sparse.linalg import spsolve
B=Path(__file__).resolve().parent.parent; P=B/'ref_nomes/png'; F=B/'fontes'; W=Path('C:/Windows/Fonts')
SAI=B/'traducao/imagens/nomes'; SAI.mkdir(parents=True,exist_ok=True)
A='art__gs4__3d__04_item__'; G='gui__gs4__'
def abre(n): return np.array(Image.open(P/f'{n}.png').convert('RGBA')).astype(float)
def salva(n,a): Image.fromarray(np.clip(a+.5,0,255).astype('uint8')).save(SAI/f'{n}.png')
lum=lambda a:a[...,:3]@np.array([.3,.59,.11])
def poli(sh,pts):
    m=Image.new('L',(sh[1],sh[0])); ImageDraw.Draw(m).polygon([tuple(p) for p in pts],fill=255); return np.array(m)>0
def caixa(sh,b): return poli(sh,[(b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])])
def preenche(a,m):
    """preenche a mascara m com solucao suave a partir da borda"""
    lab,n=nd.label(m,np.ones((3,3)))
    for k,s in enumerate(nd.find_objects(lab),1):
        y0,y1,x0,x1=max(s[0].start-1,0),min(s[0].stop+1,a.shape[0]),max(s[1].start-1,0),min(s[1].stop+1,a.shape[1])
        q=a[y0:y1,x0:x1]; mm=lab[y0:y1,x0:x1]==k; ys,xs=np.nonzero(mm); idx=-np.ones(mm.shape,int); idx[ys,xs]=range(len(ys))
        r,c,v=[],[],[]; b=np.zeros((len(ys),3)); g=np.zeros(len(ys))
        for dy,dx in((0,1),(0,-1),(1,0),(-1,0)):
            Y,X=ys+dy,xs+dx; ok=(Y>=0)&(X>=0)&(Y<mm.shape[0])&(X<mm.shape[1]); g+=ok
            i=np.nonzero(ok)[0]; j=idx[Y[i],X[i]]; d=j>=0; r+=list(i[d]);c+=list(j[d]);v+=[-1]*d.sum(); np.add.at(b,i[~d],q[Y[i[~d]],X[i[~d]],:3])
        M=sp.csc_matrix((v+list(g),(r+list(range(len(ys))),c+list(range(len(ys))))),shape=(len(ys),)*2)
        q[ys,xs,:3]=np.stack([spsolve(M,b[:,i]) for i in range(3)],1)
    return a
def limpa(a,reg,tinta,ja=None,d=3):
    """apaga a tinta dentro de reg; onde a versao japonesa nao tem tinta, copia o fundo verdadeiro dela"""
    K=nd.generate_binary_structure(2,2); m=nd.binary_dilation(tinta(a)&reg,K,d)&nd.binary_dilation(reg,K,d); o=a.copy()
    if ja is not None:
        jm=nd.binary_dilation(tinta(ja),K,d); c=m&~jm; o[c]=ja[c]; m=m&jm
    return preenche(o,m)
def texto(t,fonte,esp=0,traco=0,tam=200):
    """mascara do texto: linha de base em y=base, devolve (L,x0,base,altura de M)"""
    f=ImageFont.truetype(str(fonte),tam); cap=-f.getbbox('H',anchor='ls')[1]; w=int(f.getlength(t)+esp*tam*len(t))+200
    m=Image.new('L',(w,tam*2)); d=ImageDraw.Draw(m); x=100.; b=int(tam*1.4)
    for i,c in enumerate(t):
        d.text((x,b),c,fill=255,font=f,anchor='ls',stroke_width=int(traco*tam)); x+=(f.getlength(t[i:i+2])-f.getlength(t[i+1:i+2]) if i+1<len(t) else f.getlength(c))+esp*tam
    return m,100,b,cap,x-100-esp*tam
def deforma(m,fn,sh,n=3):
    """fn(X,Y)->(u,v) da mascara; superamostragem n"""
    M=np.array(m).astype(float)/255; r=np.zeros(sh[:2]); Y,X=np.mgrid[0:sh[0],0:sh[1]]
    for i in range(n):
        for j in range(n):
            u,v=fn(X+(j+.5)/n-.5,Y+(i+.5)/n-.5); r+=nd.map_coordinates(M,[v,u],order=1,cval=0)
    return r/n/n
def linha(sh,t,fonte,O,X,alt,esp=0,traco=0,cis=0,larg=None,perp=None):
    """texto com base comecando em O, indo na direcao de X (ponto final da base); alt=altura da maiuscula em px; perp=vetor 'para cima'"""
    m,x0,b,cap,w=texto(t,fonte,esp,traco); O=np.array(O,float); d=np.array(X,float)-O; L=np.hypot(*d); e=d/L
    up=np.array(perp,float) if perp else np.array([e[1],-e[0]]); up=up/np.hypot(*up)
    sx=(larg or L)/w if larg is not False else alt/cap; sy=alt/cap
    J=np.linalg.inv(np.array([[e[0]*sx,up[0]*sy+e[0]*cis*sy],[e[1]*sx,up[1]*sy+e[1]*cis*sy]]))
    def fn(X,Y):
        p,q=X-O[0],Y-O[1]; return J[0,0]*p+J[0,1]*q+x0, b-(J[1,0]*p+J[1,1]*q)
    return deforma(m,fn,sh)
def homog(src,dst):
    M=[];r=[]
    for (x,y),(u,v) in zip(dst,src): M+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; r+=[u,v]
    return np.append(np.linalg.solve(np.array(M,float),np.array(r,float)),1).reshape(3,3)
def quad(sh,m,dst):
    """estica a mascara inteira no quadrilatero dst (se, sd, id, ie)"""
    w,h=m.size; p=Image.new('L',(w+4,h+4)); p.paste(m,(2,2)); H=homog([(2,2),(w+2,2),(w+2,h+2),(2,h+2)],dst)
    def fn(X,Y):
        z=H[2,0]*X+H[2,1]*Y+1; return (H[0,0]*X+H[0,1]*Y+H[0,2])/z,(H[1,0]*X+H[1,1]*Y+H[1,2])/z
    return deforma(p,fn,sh)
def cola(a,al,cor):
    cor=np.asarray(cor,float); al=al[...,None]; a[...,:3]=a[...,:3]*(1-al)+cor*al; return a
def regride(orig,limpo,nucleo):
    """cor da tinta em funcao do fundo, aprendida das letras originais"""
    x=np.c_[limpo[nucleo][:,:3],np.full(nucleo.sum(),255.)]/255; y=orig[nucleo][:,:3]
    C=np.linalg.solve(x.T@x+np.eye(4)*1e-2*len(x)*np.diag([1,1,1,0])*.1+np.eye(4)*1e-6,x.T@y)
    return np.clip(np.concatenate([limpo[...,:3],np.full(limpo.shape[:2]+(1,),255.)],2)/255@C,0,255)
# ---- letras da barraca
_t=abre(A+'itm0030__textures__gs4_itm0030-00_iml4.en')
def _corta(b,lim=None):
    c=_t[b[1]:b[3],b[0]:b[2]]; s=c[...,1]/np.maximum(c[...,0],1)  # branco/cinza: G~R; pano: G<<R
    return Image.fromarray((np.clip((s-.45)/.35,0,1)*255).astype('uint8'))
def _traca(w,h,ls):
    m=Image.new('L',(w*4,h*4)); d=ImageDraw.Draw(m)
    for pts in ls: d.polygon([(x*4,y*4) for x,y in pts],fill=255)
    return m.filter(ImageFilter.GaussianBlur(9)).point(lambda v:255 if v>127 else 0).resize((w,h),Image.LANCZOS)
LET={'E':_corta((36,76,138,156)),'L':_corta((214,76,312,156)),
 'M':_traca(112,80,[[(2,4),(28,1),(26,78),(3,76)],[(84,2),(109,5),(110,77),(86,79)],[(4,4),(30,1),(64,52),(50,66)],[(84,2),(107,4),(66,66),(50,60)]]),
 'A':_traca(106,80,[[(40,2),(64,3),(28,78),(1,74)],[(42,3),(66,1),(105,73),(78,79)],[(24,47),(82,45),(84,61),(22,62)]]),
 'N':_corta((884,76,960,156))}
