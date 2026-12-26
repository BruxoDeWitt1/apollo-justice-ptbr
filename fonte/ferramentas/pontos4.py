# AA4 raio-X: completa cada camada ate passar da contagem de pontinhos da original (com menos, o jogo parece nunca concluir).
# Os extras alongam os riscos de chiado do fundo, longe das letras. Rodar depois de camadas4.py. Uso: pontos4.py [previa.png]
import sys,shutil,numpy as np,scipy.ndimage as nd
from pathlib import Path
from PIL import Image
B=Path(__file__).resolve().parent.parent; S=B/'traducao/imagens/nomes'; O=B/'ref_nomes/png'; K=B/'trabalho/backup_xray'; prev=[]
ab=lambda p:np.array(Image.open(p).convert('RGBA'))
grid=ab(O/'gui__gs4__05_minigame__xray__x_grid_iml3.png')[...,:3].astype(float)
def comp(L):
    b=grid.copy()
    for m in L: a=m[...,3:]/255.; b=b*(1-a)+m[...,:3]*a
    return b
for k in ('x05','x06','x07','x08','x09'):
    n=lambda i:f'gui__gs4__05_minigame__xray__mask_l__{k}_0{i}_iml4.en.png'
    o=[ab(O/n(i)) for i in range(5)]; L=[ab(K/n(i)) for i in range(5)]; antes=comp(L); h,w=L[0].shape[:2]; ny,nx=(h-6)//7,(w-6)//7
    c=lambda a:a[6:6+7*ny,6:6+7*nx].reshape(ny,7,nx,7)
    al=np.stack([c((a[...,3]>128).astype(float)).mean((1,3)) for a in L]); on=(al>.5).any(0); vazio=(al.max(0)==0)
    lm=c(comp(L).mean(-1)).min((1,3)); dif=c(np.abs(comp(L)-comp(o)).max(-1)).max((1,3))>3
    letra=on&dif; longe=~nd.binary_dilation(letra,np.ones((3,5))); rng=np.random.default_rng(7)  # letra = o que a traducao mudou
    chi=on&~dif&longe&(lm>32); assert chi.sum()>100; cor={}  # cor: celula -> doador (camada,y,x)
    for y,x in zip(*np.nonzero(chi)): cor[y,x]=(int(al[:,y,x].argmax()),y,x)
    alvo=[int(np.ceil((a[...,3]>128).sum()*1.01)) for a in o]; alvo=[max(t,int((a[...,3]>128).sum())) for t,a in zip(alvo,L)]; fr=list(cor); add=0
    falta=[t-int((a[...,3]>128).sum()) for t,a in zip(alvo,L)]
    while max(falta)>0:
        y,x=fr[rng.integers(len(fr))]; x2=x+int(rng.choice([-1,1])); 
        if not(1<=x2<nx-1 and vazio[y,x2] and longe[y,x2]): continue
        i=int(np.argmax(falta)); j,yy,xx=cor[y,x]; s=np.s_[6+7*y:13+7*y,6+7*x2:13+7*x2]; d=np.s_[6+7*yy:13+7*yy,6+7*xx:13+7*xx]
        L[i][s]=L[j][d]; L[i][s][...,3]=255; vazio[y,x2]=False; cor[y,x2]=cor[y,x]; fr.append((y,x2)); falta[i]-=49; add+=1
    A=np.stack([a[...,3]>128 for a in L]); assert (A.sum(0)>1).sum()==0
    for i,a in enumerate(L): Image.fromarray(a).save(S/n(i))
    print(k,'extras',add,'original',[int((a[...,3]>128).sum()) for a in o],'agora',A.sum((1,2)).tolist(),'letras',int(letra.sum()))
    if k in('x05','x09'): prev.append(np.hstack([antes,comp(L)]))
if len(sys.argv)>1: Image.fromarray(np.vstack(prev).clip(0,255).astype('uint8')).save(sys.argv[1])
