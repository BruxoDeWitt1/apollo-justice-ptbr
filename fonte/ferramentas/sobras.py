# sobras achadas na conferencia final: painel da orca (AA5), extintor (AA6) e placas de miniaturas
import sys; from cartazes6 import *; from pinta import P,SAI,F,W,lum,cola,preenche
import cv2
ab=lambda n,d=P:np.array(Image.open(next(d.glob('*'+n+'_iml*.en.png'))).convert('RGBA')).astype(float)
def sg(n,a):
    for f in P.glob('*'+n+'_iml*.en.png'): Image.fromarray(np.clip(a+.5,0,255).astype('uint8')).save(SAI/f.name)
def cxm(sh,c): m=np.zeros(sh[:2],bool); m[c[1]:c[3],c[0]:c[2]]=1; return m
def medida(sh,t,f,x0,x1,b,cap,**k):
    return poe(sh,t,f,x0,x1,b,cap,maxw=x1-x0,**k)
def orca():
    KA=F/'fotk-yoongothic790.otf'; SE=F/'fot-rodincattleyapro-b.otf'; GO=F/'fot-udkakugo_smallpr6-b.otf'
    for n in('gs5_bg0200_07_bm_nomip','gs5_bg0201_07_bm_nomip'):
        o=ab(n); a=ab(n,SAI); a[644:1012,260:853]=o[644:1012,260:853]; y=cxm(a.shape,(392,680,732,728)); am=np.median(o[684:720,384:392,:3].reshape(-1,3),0); L=lum(o); m=nd.binary_dilation(y&(np.abs(o[...,:3]-am).max(-1)>13),iterations=3)&cxm(a.shape,(392,681,732,729)); r=np.abs(o[...,:3]-np.array([178,48,52])).max(-1)<60; r&=(o[...,0]-o[...,1])>75; m&=~nd.binary_dilation(r,iterations=1); a[m,:3]=am
        M=medida(a.shape,'Curiosidades da Orca',KA,396,728,717,30,alin='c',traco=.02); cola(a,nd.shift(M,(4,3.5),order=1),(62,52,16)); cola(a,M,(255,255,255))
        z=cxm(a.shape,(333,886,533,907)); m=nd.binary_dilation(z&(lum(o)<128),iterations=2)&z; a=preenche(a,m); c=(48,28,14); M=medida(a.shape,'Baleia assassina',KA,337,452,903,13.5,traco=.01); cola(a,M,c); cola(a,medida(a.shape,'(Orcinus orca)',SE,458,530,903,9.5,traco=.02),c)
        a[937:972,324:688,:3]=255
        for t,b in(('Pareço um peixe, mas sou mamífero, igual a você!',948.5),('Sou uma baleia com dentes, da família dos golfinhos!',966)): cola(a,medida(a.shape,t,GO,327,684,b,8.6,cis=.0),(28,28,28))
        sg(n,a); print(n)
def fogo():
    n='gs6_bg0110_12_bm'; a=ab(n); z=cxm(a.shape,(922,34,972,180)); m=nd.binary_dilation(z&(a[...,1]>70)&(a[...,2]>70),iterations=3); a=preenche(a,m); M=medida((200,200),'FOGO',W/'ariblk.ttf',30,170,120,34,alin='c'); R_=np.rot90(M); y,x=np.nonzero(R_>.5); full=np.zeros(a.shape[:2]); oy=107-(y.min()+y.max())//2; ox=946-(x.min()+x.max())//2; Y0,X0=y.min()-3,x.min()-3; Y1,X1=y.max()+4,x.max()+4; full[Y0+oy:Y1+oy,X0+ox:X1+ox]=R_[Y0:Y1,X0:X1]; cola(a,full,(255,255,255)); sg(n,a); print(n)
def leva(th,tx,qs,qd,ref=1,fixo=0,so=0,mn=-1):
    """placa tx (quad qs) -> miniatura th (quad qd), com ajuste fino por ECC"""
    d=ab(th); o,t=ab(tx),ab(tx,SAI); H=cv2.getPerspectiveTransform(np.float32(qs),np.float32(qd)); sh=d.shape[:2]; s=max(.1,.42*(1/np.sqrt(abs(np.linalg.det(H[:2,:2])))-1)); G=cv2.GaussianBlur(o.astype(np.float32),(0,0),s); T=cv2.GaussianBlur(t.astype(np.float32),(0,0),s); dl=lum(d).astype(np.float32); x0,y0=[int(v)-1 for v in np.min(qd,0)]; x1,y1=[int(v)+2 for v in np.max(qd,0)]; x0,y0=max(0,x0),max(0,y0)
    z0=np.zeros(o.shape[:2],np.uint8); cv2.fillConvexPoly(z0,np.int32(qs),1); D=np.array([[1,0,x0],[0,1,y0],[0,0,1.]])
    def nota(H):
        z=cv2.warpPerspective(z0,H,sh[::-1])>0; w=cv2.warpPerspective(lum(G).astype(np.float32),H,sh[::-1]); return np.corrcoef(w[z],dl[z])[0,1]
    B=(nota(H),H)
    if ref:
        for md in(cv2.MOTION_AFFINE,cv2.MOTION_HOMOGRAPHY):
            A=np.linalg.inv(B[1])@D; A/=A[2,2]; A=A.astype(np.float32)
            try: _,A2=cv2.findTransformECC(dl[y0:y1,x0:x1],lum(G).astype(np.float32),A if md==cv2.MOTION_HOMOGRAPHY else A[:2],md,(3,200,1e-6),z0*255,1)
            except cv2.error as e: continue
            A2=np.vstack([A2,[0,0,1]]) if A2.shape[0]==2 else A2; Hn=np.linalg.inv(A2@np.linalg.inv(D)); Hn/=Hn[2,2]; q=nota(Hn)
            if q>B[0]: B=(q,Hn)
    q,H=B; print(th,round(q,2));
    if q<mn: return
    w=lambda v:cv2.warpPerspective(v,H,sh[::-1]); O,N=w(G)[...,:3],w(T)[...,:3]; z=w(z0)>0; X=np.concatenate([O,np.ones(sh+(1,))],-1); M=np.vstack([np.eye(3)*fixo,np.zeros((1,3))]) if fixo else np.linalg.lstsq(X[z],d[...,:3][z],rcond=None)[0]; ch=(w((np.abs(o-t).max(-1)>8).astype(np.float32))>.03)&z; m=nd.gaussian_filter(nd.binary_dilation(ch).astype(float),.5)[...,None]; NN=np.concatenate([N,np.ones(sh+(1,))],-1)@M; r=ab(th,SAI) if list(SAI.glob('*'+th+'_iml*.en.png')) and (so or not fixo) else d.copy(); m=nd.gaussian_filter(z.astype(float),.5)[...,None] if fixo and not so else m; r[...,:3]=r[...,:3]*(1-m)+NN*m; sg(th,r); print(th,'encaixe',round(q,2))
def credito():
    n='credit_image16'; d=ab(n); tx='gs5_bg0402_02_bm_nomip'; o,t=ab(tx),ab(tx,SAI); bx=(900,60,1750,480); sf=cv2.SIFT_create(9000,contrastThreshold=.004)
    g8=lambda v:cv2.createCLAHE(4,(8,8)).apply(np.clip(v,0,255).astype(np.uint8)); ga=g8(lum(o)[bx[1]:bx[3],bx[0]:bx[2]]); dl=lum(d); gb=g8((dl*2.6)[60:460,1000:1900]); ka,da=sf.detectAndCompute(ga,None); kb,db=sf.detectAndCompute(gb,None); mt=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.8*q.distance]
    H,ok=cv2.findHomography(np.float32([ka[p.queryIdx].pt for p in mt])+np.float32(bx[:2]),np.float32([kb[p.trainIdx].pt for p in mt])+np.float32([1000,60]),cv2.RANSAC,2); print('pontos',int(ok.sum())); sh=d.shape[:2]; w=lambda v:cv2.warpPerspective(v.astype(np.float32),H,sh[::-1]); z0=np.zeros(o.shape[:2]); z0[150:350,1000:1620]=1; z=(w(z0)>.5)&cxm(sh,(1090,150,1700,420)); O,N=w(o)[...,:3],w(t)[...,:3]; X=np.concatenate([O,np.ones(sh+(1,))],-1); pv=[(0,0),(110,0),(120,110),(128,150),(108,200),(99,284),(86,205),(76,218),(57,272),(42,312),(78,330),(84,366),(0,366)]; from PIL import ImageDraw; im=Image.new('L',sh[::-1]); ImageDraw.Draw(im).polygon([(1050+x*.875,120+y*.875) for x,y in pv],fill=255); livre=~nd.binary_dilation(np.array(im)>0,iterations=1); z&=livre; use=z.copy()
    for k in range(12): M=np.linalg.lstsq(X[use],d[...,:3][use],rcond=None)[0]; e=np.abs(X@M-d[...,:3]).max(-1); use=z&(e<max(4,np.percentile(e[z],88)))
    print('erro',np.median(e[use])); vis=livre; ch=nd.binary_dilation(w((np.abs(o-t).max(-1)>8)*1.)>.05,iterations=1)&z&vis; D=np.where(use[...,None],d[...,:3]-X@M,0); g=nd.gaussian_filter(use.astype(float),45); res=np.stack([nd.gaussian_filter(D[...,i],45)/np.maximum(g,.05) for i in range(3)],-1); NN=np.concatenate([N,np.ones(sh+(1,))],-1)@M+res; m=nd.gaussian_filter(ch.astype(float),.6)[...,None]; d[...,:3]=d[...,:3]*(1-m)+NN*m; sg(n,d)
def minis():
    k=2048/900; q=lambda L,f=1:[(x*f,y*f) for x,y in L]; r=332/506
    Q=ab('gs5_bg0202_02_va00_bm_nomip').shape[1]/900; leva('actiongs5_33_thumb','gs5_bg0202_02_va00_bm_nomip',q([(535,90),(782,155),(365,805),(45,710)],Q),[(299,112),(322,119.5),(287,180),(256.5,172.5)],0,.97)
    T_='gs6_bg0112_01_bm_nomip'; leva('actiongs6_19_thumb',T_,[(1223,543),(1550,543),(1550,643),(1223,643)],[(215.3,22),(284.7,22),(284.7,43.8),(215.3,43.8)],0,.93,1)
    for a,b in(((425,1160,545,1240),(71,140,90,154)),((235,1375,345,1450),(125,90,141,102))):
        X=lambda v:[(v[0],v[1]),(v[2],v[1]),(v[2],v[3]),(v[0],v[3])]; leva('actiongs6_19_thumb',T_,X(a),X(b),1,0,1,.75)
    n='actiongs6_24_thumb'; a=ab(n); z=cxm(a.shape,(12,83,37,90)); a[z,:3]=np.median(a[z&(lum(a)>150)],0)[:3]; cola(a,medida(a.shape,'Porão',W/'arialbd.ttf',12,37,89,5,alin='c'),(20,20,20)); sg(n,a)
def caixa_():
    tx='gs5_bg0300_chr215_box_bm_nomip'; o,t=ab(tx)[:,:1024],ab(tx,SAI)[:,:1024]; sf=cv2.SIFT_create(6000,contrastThreshold=.008); print(o.shape)
    for n in('event3_22_0','event3_25_0'):
        d=ab(n); r=ab(n,SAI); B_=(1350,790,1580,980); k=4; r[780:990,1310:1580]=d[780:990,1310:1580]; g=lambda v:np.clip(v,0,255).astype(np.uint8); ga=cv2.resize(g(lum(o)),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA); gb=cv2.resize(g(lum(d)[B_[1]:B_[3],B_[0]:B_[2]]),None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC); ka,da=sf.detectAndCompute(ga,None); kb,db=sf.detectAndCompute(gb,None); mt=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.8*q.distance]
        H,ok=cv2.findHomography(np.float32([ka[p.queryIdx].pt for p in mt])/.6,np.float32([kb[p.trainIdx].pt for p in mt])/k+np.float32(B_[:2]),cv2.RANSAC,1.5); print(n,len(mt),int(ok.sum()),(H@np.array([[0,0,1],[720,0,1],[720,560,1.]]).T/(H@np.array([[0,0,1],[720,0,1],[720,560,1.]]).T)[2]).T.round(0).tolist())
        sh=d.shape[:2]; s=.42*(1/np.sqrt(abs(np.linalg.det(H[:2,:2])))-1); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),max(s,.1)),H,sh[::-1]); O,N=w(o)[...,:3],w(t)[...,:3]; z=np.zeros(o.shape[:2]); z[10:830,10:800]=1; z=w(z)>.98; ch=(w((np.abs(o-t).max(-1)>8)*1.)>.05)&z; X=np.concatenate([O,np.ones(sh+(1,))],-1); use=z.copy()
        for q in range(8): M=np.linalg.lstsq(X[use],d[...,:3][use],rcond=None)[0]; e=np.abs(X@M-d[...,:3]).max(-1); use=z&(e<max(10,np.percentile(e[z],75)))
        print('erro',np.median(e[z])); m=nd.gaussian_filter(nd.binary_dilation(ch).astype(float),.5)[...,None]; r[...,:3]=r[...,:3]*(1-m)+(np.concatenate([N,np.ones(sh+(1,))],-1)@M)*m; sg(n,r)
if __name__=='__main__':
    for f in sys.argv[1:]: globals()[f]()
