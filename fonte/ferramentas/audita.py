# trechos que mudam entre os idiomas oficiais mas ficaram iguais ao ingles na versao PT
import sys,os,re; from pinta import *; import cv2
from multiprocessing import Pool
S=os.environ['S']; ab=lambda f:np.array(Image.open(f).convert('RGBA')).astype(np.int16)
def um(n):
    g='lang4' if 'gs4' in n else 'lang5' if 'gs5' in n else 'lang6'; b=re.sub(r'\.en\.png$','',n).split('__')[-1]; L=B/'ref_nomes'/g; e=ab(P/n); t=ab(SAI/n); V=[]
    if e.shape!=t.shape: return n,'TAMANHO',[]
    for l in('fr','de','ja0','ja','ko'):
        f=L/f'{b}.{l}.png'
        if f.exists():
            o=ab(f)
            if o.shape==e.shape: V.append(np.abs(o-e).max(-1)>45)
    if len(V)<2: return n,'sem idiomas',[]
    m=np.sum(V,0)>=2; ig=np.abs(t-e).max(-1)<=3; lb,c=nd.label(nd.binary_dilation(m,iterations=max(4,e.shape[1]//200))); X=[]
    for i,s in enumerate(nd.find_objects(lb),1):
        k=(lb[s]==i)&m[s]; a=k.sum(); 
        if a>=max(60,e.size/4*2.5e-5) and (k&ig[s]).sum()>.85*a: X.append((int(a),s))
    return n,'ok',sorted(X,key=lambda v:-v[0])[:6]
if __name__=='__main__':
    C=[]; k={}
    with Pool(7) as p:
        for n,st,X in p.imap(um,sorted(f.name for f in SAI.glob('*.en.png') if 'launcher' not in f.name),4):
            k[st]=k.get(st,0)+1
            for a,s in X:
                e=ab(P/n); y0,y1,x0,x1=max(0,s[0].start-8),s[0].stop+8,max(0,s[1].start-8),s[1].stop+8; v=e[y0:y1,x0:x1].astype(float); v=(v[...,:3]*(v[...,3:]/255)+90*(1-v[...,3:]/255)).astype('uint8'); r=min(236/v.shape[1],130/v.shape[0],4); v=cv2.resize(v,None,fx=r,fy=r,interpolation=cv2.INTER_AREA if r<1 else cv2.INTER_CUBIC); z=np.zeros((150,240,3),'uint8'); z[16:16+v.shape[0],:v.shape[1]]=v; nm=re.sub(r'_bm.*|_iml.*','',n.split('__')[-1]); cv2.putText(z,('4' if 'gs4' in n else '5' if 'gs5' in n else '6')+' '+nm[:20]+f' {x0},{y0}',(2,11),0,.36,(255,255,0),1); C.append(z)
    print(k,len(C))
    while len(C)%8: C.append(C[0]*0)
    for j in range(0,len(C),112): Image.fromarray(np.vstack([np.hstack(C[i:i+8]) for i in range(j,min(j+112,len(C)),8)])).save(f'{S}/au{j//112}.jpg',quality=92)
