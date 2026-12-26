# fundo limpo de uma imagem a partir das 7 linguas do jogo: por pixel, o valor em que mais linguas concordam
from pinta import *
import glob
LG=B/'ref_nomes/lang'
def pilha(n):
    fs=sorted(LG.glob(n+'.*.png')); return [f.name.split('.')[-2] for f in fs],np.stack([np.array(Image.open(f).convert('RGBA')).astype(np.int16) for f in fs])
def fundo(n,tol=36,sem=(),minimo=2,folga=2):
    """devolve (fundo, mascara duvidosa). Pixel duvidoso = menos de `minimo`+1 linguas de acordo"""
    ls,A=pilha(n); A=A[[i for i,l in enumerate(ls) if l not in sem]].astype(np.int32); k=len(A); dif=(np.abs(A-A[:1]).max(-1).max(0)>10); o=A[0].copy().astype(float); ys,xs=np.nonzero(nd.binary_dilation(dif,iterations=2)); 
    if len(ys)==0: return o,dif&False
    V=A[:,ys,xs,:]; D=np.abs(V[:,None]-V[None]).max(-1); ac=(D<tol).sum(1); s=ac*10000-D.sum(1); b=s.argmax(0); o[ys,xs]=V[b,range(len(ys))]; d=np.zeros(dif.shape,bool); d[ys,xs]=ac[b,range(len(ys))]<=minimo; return o,nd.binary_dilation(nd.binary_opening(d),iterations=folga)
if __name__=='__main__':
    import sys
    for n in sys.argv[2:]:
        a,d=fundo(n); print(n,d.sum()); Image.fromarray(np.clip(a,0,255).astype('uint8')).save(f'{sys.argv[1]}/f_{n}.png'); Image.fromarray((d*255).astype('uint8')).save(f'{sys.argv[1]}/f_{n}_m.png')
