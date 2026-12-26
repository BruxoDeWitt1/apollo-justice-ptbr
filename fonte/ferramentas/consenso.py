# fundo verdadeiro: em cada ponto usa a lingua que mais concorda com as outras (as letras mudam de lugar, o fundo nao)
from cen import *
import sys
def consenso(n,reg=None,jan=7,tol=10):
    ls,A=pilha(base(nm(n))); A=[a.astype(np.float32) for a in A]; U=[];nome=[]
    for l,a in zip(ls,A):
        if a.shape!=A[0].shape or any(np.abs(a[...,:3]-u[...,:3]).max()<40 and np.abs(a-u).mean()<.5 for u in U): continue
        U.append(a); nome.append(l)
    U=np.stack(U); k=len(U); C=np.zeros(U.shape[:3],np.float32); D=np.zeros(U.shape[:3],np.float32)
    for i in range(k):
        for j in range(i+1,k):
            e=cv2.dilate(np.abs(U[i]-U[j])[...,:3].max(-1),np.ones((jan,jan))); g=(e<tol*2.2).astype(np.float32); C[i]+=g; C[j]+=g
    C=np.stack([cv2.GaussianBlur(c,(0,0),2) for c in C]); b=C.argmax(0); y,x=np.indices(b.shape); r=U[b,y,x].astype(float); conf=C.max(0); print(n,nome,'sem par %.4f'%(conf<.5).mean()); return r,conf
if __name__=='__main__':
    for n in sys.argv[1:]:
        r,c=consenso(n); Image.fromarray(np.clip(r+.5,0,255).astype('uint8')).save(CL/f'c_{n}.png'); Image.fromarray(np.clip(c*60,0,255).astype('uint8')).save(CL/f'k_{n}.png')
