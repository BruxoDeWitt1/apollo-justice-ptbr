# miniaturas do menu da coletanea (galeria, cenas, topo) refeitas a partir das artes grandes ja traduzidas dos 3 jogos
import sys,re,pickle; from final4 import *
from multiprocessing import Pool
R=P; T=SAI; PK='menu4.pkl'
def carrega(p): return np.array(Image.open(p).convert('RGBA')).astype(float)
def desc(a,n,mx=700):
    k=min(1,mx/max(a.shape)); g=np.where(a[...,3]>128,lum(a),110).astype('uint8'); g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); s=cv2.SIFT_create(n,contrastThreshold=.02); q,d=s.detectAndCompute(g,None); return (np.float32([t.pt for t in q])/k if q else np.zeros((0,2),np.float32)),d
def ind(n):
    a=carrega(R/n); return (n,a.shape[:2])+desc(a,1200) if a.shape[1]>=700 and a.shape[0]>=500 else None
def alvo(t):
    d=carrega(R/t); f=2 if d.shape[1]<900 else 1; D=cv2.resize(d.astype(np.float32),None,fx=f,fy=f,interpolation=cv2.INTER_CUBIC); D=np.clip(D,0,255); kb,db=desc(D,4000,5000); kb=kb/f; J=re.search(r'gs([456])_',t); j='gs'+J.group(1) if J else 'gs4'; Q=[]
    for n,sh,ka,da in pickle.load(open(PK,'rb')):
        if f'__{j}__' not in n and f'_{j}_' not in n or da is None: continue
        m=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.75*q.distance]
        if len(m)<12: continue
        H,ok=cv2.findHomography(ka[[p.queryIdx for p in m]],kb[[p.trainIdx for p in m]],cv2.RANSAC,2.5)
        if H is not None and ok.sum()>=12 and .02<abs(np.linalg.det(H[:2,:2]))<9: Q.append((int(ok.sum()),n,H))
    Q.sort(key=lambda v:-v[0]); r=d.copy(); mu=np.zeros(d.shape[:2],bool); inf=[]; C=[]
    for q,n,H in Q[:6]:
        if q<max(40,.3*Q[0][0]): break
        C.append((leva3(d,d,n,H,mu)[3],q,n,H))
    C.sort(key=lambda v:v[0])
    for e,q,n,H in C[:3]:
        if e>max(1.7*C[0][0],6): break
        r,z,zz,e=leva3(d,r,n,H,mu); mu|=nd.binary_dilation(z,iterations=3); inf.append((q,n[-34:-12],int(z.sum()),int(zz),round(e,1)))
    if mu.any(): salva(t[:-4],r)
    return t.replace('gui__launcher__','')[-46:-12],inf
def leva3(d,r,n,H,ja,ml=30,viz=.5):
    o,v_=carrega(R/n),carrega(T/n); sh=d.shape[:2]; k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); s=max(.05,.42*(1/k-1)); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),s),H,(sh[1],sh[0]),flags=cv2.INTER_LINEAR)
    O,N=w(o)[...,:3],w(v_)[...,:3]; v=w((o[...,3]>200)*1.)>.98; ch=(w((np.abs(o-v_).max(-1)>5)*1.)>.03)&v&~ja; ty=(w((np.abs(o-v_).max(-1)>5)*1.)>.03).sum()
    X=np.concatenate([O,np.ones(sh+(1,))],-1); use=v&(d[...,3]>200)
    for it in range(10): M=np.linalg.lstsq(X[use],d[...,:3][use],rcond=None)[0]; e=np.abs(X@M-d[...,:3]).max(-1); use=v&(e<max(10,np.percentile(e[v],66-2*it)))
    N=np.concatenate([N,np.ones(sh+(1,))],-1)@M; med=float(np.median(e[v])); ok=np.ones(sh,bool) if med<=20 else nd.binary_closing(nd.gaussian_filter((e<40).astype(float),2.5)>.45,iterations=3); m=nd.binary_dilation(ch,iterations=1)&v&~ja&ok
    res=np.stack([nd.gaussian_filter(np.where(use,d[...,i]-(X@M)[...,i],0),9)/np.maximum(nd.gaussian_filter(use.astype(float),9),.05) for i in range(3)],-1)
    g=nd.gaussian_filter(m.astype(float),.6)[...,None]*ok[...,None]; r=r.copy(); r[...,:3]=np.clip(r[...,:3]*(1-g)+(N+res)*g,0,255); return r,m,ty,float(np.median(e[v]))
def lista():
    return [p.name for p in sorted(R.glob('gui__launcher*.en.png')) if re.search('bgthumb|artview|title_wallpaper|moviegs4|thumbnail_iml',p.name)]
if __name__=='__main__':
    if sys.argv[1]=='ind':
        with Pool(8) as p: r=[x for x in p.imap_unordered(ind,[q.name for q in T.glob('*.png') if 'launcher' not in q.name],4) if x]
        pickle.dump(r,open(PK,'wb')); print(len(r))
    else:
        L=lista() if sys.argv[1]=='tudo' else [p for p in lista() if re.search(sys.argv[1],p)] or [p.name for p in R.glob('gui__launcher*.en.png') if re.search(sys.argv[1],p.name)]
        with Pool(6) as p:
            for x in p.imap(alvo,L): print(*x,flush=True)
