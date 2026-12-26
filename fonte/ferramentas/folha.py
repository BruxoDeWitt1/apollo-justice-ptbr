# folha de comparacao: original | traduzido, para nomes completos que casem com o padrao
import sys,re; from pinta import *; import cv2
o,pat,w,c=sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4]); L=sorted(p.name for p in SAI.glob('*.png') if re.search(pat,p.name)); X=[]
if len(sys.argv)>5: a,b=map(int,sys.argv[5].split(':')); L=L[a:b]
for n in L:
    u=[np.array(Image.open(q/n).convert('RGB')) for q in(P,SAI)]; h=int(u[0].shape[0]*w/u[0].shape[1]); u=[cv2.resize(v,(w,h),interpolation=cv2.INTER_CUBIC) for v in u]; t=np.hstack(u); cv2.putText(t,n[-34:-12],(4,14),0,.5,(255,255,0),1); X.append(t)
H=max(x.shape[0] for x in X); X=[np.pad(x,((0,H-x.shape[0]+4),(0,6),(0,0))) for x in X]
while len(X)%c: X.append(np.zeros_like(X[0]))
Image.fromarray(np.vstack([np.hstack(X[i:i+c]) for i in range(0,len(X),c)])).save(o,quality=93); print(len(L))
