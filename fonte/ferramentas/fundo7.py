# fundo verdadeiro: ignora letras (cor + contorno) de cada lingua, vota entre as linguas livres e so inventa onde todas tem letra
from cen import *
def fundo(n,reg,tinta,dil,a=None,langs=None,jan=5,tol=14,dil2=None):
    a=en(n) if a is None else a; ls,A=pilha(base(nm(n))); y,x=np.nonzero(reg); J=(slice(max(0,y.min()-3),y.max()+4),slice(max(0,x.min()-3),x.max()+4)); R=reg[J]; V=[];T=[];q=a[J]
    for l,v in zip(ls,A):
        if langs and l not in langs: continue
        v=v[J].astype(np.float32); V.append(v[...,:3]); T.append(cv2.dilate(tinta(v).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*dil+1,)*2))>0)
    V=np.stack(V); T=np.stack(T); k=len(V); C=np.full(T.shape,-1.,np.float32); C[~T]=0
    for i in range(k):
        for j in range(k):
            if i==j: continue
            g=(cv2.blur(np.abs(V[i]-V[j]).max(-1),(jan,jan))<tol)&~T[j]; C[i]+=np.where(T[i],0,g)
    E=np.stack([cv2.GaussianBlur(np.where(t,-1,c).astype(np.float32),(0,0),1.5) for c,t in zip(C,T)]); E[T]=-9; b=E.argmax(0); yy,xx=np.indices(b.shape); r=V[b,yy,xx].astype(float); nada=T.all(0); eu=cv2.dilate(tinta(q.astype(np.float32)).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*(dil+2)+1,)*2))>0
    al=nd.gaussian_filter((eu&R).astype(float),1.); al=np.where(eu&R,1,al*R)[...,None]; q[...,:3]=q[...,:3]*(1-al)+r*al; z=nada&eu&R; z=nd.binary_dilation(z,iterations=1)&R; print(n,'inventado %.3f da area apagada'%(z.sum()/max(1,(eu&R).sum()))); preenche(q,z); return a,(J,z)
