# miniaturas de cenas 3D: cada placa traduzida das texturas e levada com a sua propria homografia
import sys,re; from pinta import *; import cv2
from multiprocessing import Pool
R,T=P,SAI; car=lambda p:np.array(Image.open(p).convert('RGBA')).astype(float)
AL={'actiongs5_16_':'gs5_bg0302','actiongs5_28_':'gs5_bg0402','actiongs5_33_':'gs5_bg02','actiongs5_7_':'gs5_bg01','actiongs6_18_':'gs6_bg0115','actiongs6_19_':'gs6_bg0112','actiongs6_24_':'gs6_bg','actiongs6_39_':'gs6_bg0513','actiongs6_34_':'gs6_bg','topmenu__tex__thumbnail':'gs4_title_wallpaper01_iml'}
def reg(n):
    o,t=car(R/n),car(T/n); c=np.abs(o-t).max(-1)>10; 
    if o.shape!=t.shape or not c.any(): return []
    s=max(o.shape)/1024; lb,k=nd.label(nd.binary_dilation(c[::2,::2],iterations=int(7*s)),np.ones((3,3))); X=[]
    for q in nd.find_objects(lb):
        y0,y1,x0,x1=[2*v for v in(q[0].start,q[0].stop,q[1].start,q[1].stop)]
        if (y1-y0)*(x1-x0)<900*s*s: continue
        X.append((n,y0,y1,x0,x1))
    return X
def pts(g,k,n=1500,ct=.01):
    g=np.clip(g,0,255).astype(np.uint8); g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC); q,d=cv2.SIFT_create(n,contrastThreshold=ct,edgeThreshold=15).detectAndCompute(g,None); return (np.float32([p.pt for p in q])/k if q else np.zeros((0,2),np.float32)),d
def um(a):
    alvo_,(n,y0,y1,x0,x1)=a; d=car(R/alvo_)[...,:3]; o=car(R/n); m=int(.35*max(y1-y0,x1-x0))+20; Y0,Y1,X0,X1=max(0,y0-m),min(o.shape[0],y1+m),max(0,x0-m),min(o.shape[1],x1+m); oc=o[Y0:Y1,X0:X1]; g=np.where(oc[...,3]>90,lum(oc),110); kb,db=pts(lum(d),4,9000,.006); B=None
    if db is None: return None
    for L in (70,130,240,420):
        k=min(1,L*4/max(g.shape)); ka,da=pts(g,k)
        if da is None or len(da)<6: continue
        mt=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.82*q.distance]
        if len(mt)<7: continue
        a_,b_=ka[[p.queryIdx for p in mt]],kb[[p.trainIdx for p in mt]]; H,ok=cv2.findHomography(a_,b_,cv2.RANSAC,1.3,maxIters=8000)
        if H is None: continue
        q=int(ok.sum()); c=cv2.perspectiveTransform(np.float32([[[x0-X0,y0-Y0],[x1-X0,y0-Y0],[x1-X0,y1-Y0],[x0-X0,y1-Y0]]]),H)[0]; ar=cv2.contourArea(c)
        if q<8 or not cv2.isContourConvex(c) or ar<60 or ar>1.5*(y1-y0)*(x1-x0): continue
        W_=cv2.warpPerspective(np.dstack([cv2.GaussianBlur(oc,(0,0),max(.1,.45*(np.sqrt((y1-y0)*(x1-x0)/ar)-1)))]).astype(np.float32),H,(d.shape[1],d.shape[0])); z=np.zeros(d.shape[:2],np.uint8); cv2.fillConvexPoly(z,c.astype(np.int32),1); z=(z>0)&(W_[...,3]>200)
        if z.sum()<50: continue
        r=np.corrcoef(lum(W_)[z],lum(d)[z])[0,1]
        if B is None or r>B[0]: B=(r,q,H,(n,Y0,Y1,X0,X1),z)
    if B is None or B[0]<.8:
        try: C=molde(d,oc,(x0-X0,y0-Y0,x1-X0,y1-Y0),(n,Y0,Y1,X0,X1))
        except cv2.error: C=None
        if C and (B is None or C[0]>B[0]): B=C
    return B
def molde(d,oc,cx,inf):
    a0,b0,a1,b1=cx; p=12*max(1,int(max(oc.shape)/900)); a0,b0,a1,b1=max(0,a0-p),max(0,b0-p),min(oc.shape[1],a1+p),min(oc.shape[0],b1+p); t=oc[b0:b1,a0:a1]; al=t[...,3]>128; 
    if al.mean()<.3: return None
    D=cv2.resize(np.clip(d,0,255).astype(np.float32),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); tc=t[...,:3].copy(); tc[~al]=tc[al].mean(0); L=[]; hh,ww=tc.shape[:2]
    for k in np.geomspace(.12,1.1,34):
        for q in (.8,.9,1,1.12,1.25):
            w_,h_=int(ww*k*q),int(hh*k)
            if w_<18 or h_<18 or w_*h_<700 or w_>D.shape[1]*.6 or h_>D.shape[0]*.8: continue
            u=cv2.resize(tc.astype(np.float32),(w_,h_),interpolation=cv2.INTER_AREA); c=cv2.matchTemplate(D,u,cv2.TM_CCOEFF_NORMED); _,m,_,(x,y)=cv2.minMaxLoc(c); L.append((m,w_/ww,h_/hh,x,y))
    if not L: return None
    L.sort(reverse=True); B=None
    for m,sx,sy,x,y in L[:4]:
        H=np.array([[sx/2,0,x/2-a0*sx/2],[0,sy/2,y/2-b0*sy/2],[0,0,1.]]); G=lum(oc); G[oc[...,3]<128]=np.median(G[oc[...,3]>=128]); G=cv2.GaussianBlur(G.astype(np.float32),(0,0),max(.1,.45*(2/np.sqrt(sx*sy)-1))); mk=((oc[...,3]>128)*255).astype(np.uint8); z0=np.zeros(mk.shape,np.uint8); z0[b0:b1,a0:a1]=1; mk*=z0; Hi=np.linalg.inv(H); Hi/=Hi[2,2]; dl=lum(d).astype(np.float32); x_0,y_0,x_1,y_1=[int(v) for v in(max(0,x/2-3),max(0,y/2-3),(x+ww*sx)/2+3,(y+hh*sy)/2+3)]
        # ECC: imagem de entrada = textura, modelo = pedaco da miniatura
        A=Hi@np.array([[1,0,x_0],[0,1,y_0],[0,0,1.]]); A/=A[2,2]
        try: _,A2=cv2.findTransformECC(dl[y_0:y_1,x_0:x_1],G,A.astype(np.float32),cv2.MOTION_HOMOGRAPHY,(3,120,1e-5),mk,1)
        except cv2.error: A2=A
        Hf=np.linalg.inv(A2@np.array([[1,0,-x_0],[0,1,-y_0],[0,0,1.]]))
        for H_ in (H,Hf/Hf[2,2]):
            W_=cv2.warpPerspective(np.dstack([G,oc[...,3]]).astype(np.float32),H_,(d.shape[1],d.shape[0])); z=cv2.warpPerspective(z0,H_,(d.shape[1],d.shape[0]))>0; z&=W_[...,1]>200
            if z.sum()<60: continue
            rr=np.corrcoef(W_[...,0][z],dl[z])[0,1]
            if B is None or rr>B[0]: B=(rr,-1,H_,inf,z)
    return B if B and B[0]>.72 else None
if __name__=='__main__':
    with Pool(8) as p:
        for k,f in AL.items():
            if len(sys.argv)>1 and not re.search(sys.argv[1],k): continue
            al=next(q.name for q in R.glob('gui__launcher*.en.png') if k in q.name); J=[x for n in sorted(q.name for q in T.glob('*.png') if re.search(f,q.name) and '_thumb' not in q.name) for x in reg(n)]
            Q=sorted([x for x in p.map(um,[(al,j) for j in J],2) if x and (x[0]>.6 if x[1]>0 else (x[4].sum()>330 and x[0]>.72) or (x[4].sum()>90 and x[0]>.82))],key=lambda v:-v[0]); d=car(R/al); r=d.copy(); sh=d.shape[:2]; ja=np.zeros(sh,bool); print(k,len(J),len(Q),flush=True)
            for c,q,H,(n,Y0,Y1,X0,X1),z in Q:
                if (ja&z).sum()>.15*z.sum(): continue
                o,t=car(R/n)[Y0:Y1,X0:X1],car(T/n)[Y0:Y1,X0:X1]; s=max(.1,.42*(np.sqrt((abs(np.linalg.det(H[:2,:2]))**-1))-1)); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),s),H,(sh[1],sh[0]),flags=cv2.INTER_LINEAR); O,N=w(o),w(t); Xo=np.concatenate([O[...,:3],np.ones(sh+(1,))],-1); use=z.copy()
                for it in range(8): M=np.linalg.lstsq(Xo[use],d[...,:3][use],rcond=None)[0]; e=np.abs(Xo@M-d[...,:3]).max(-1); use=z&(e<max(12,np.percentile(e[z],80)))
                ch=w((np.abs(o-t).max(-1)>8)*1.)>.05; ok=nd.binary_closing(nd.gaussian_filter((e<55).astype(float),1.5)>.45,iterations=2); m=nd.binary_dilation(ch)&nd.binary_dilation(z,iterations=2)&(O[...,3]>200)&ok; D=np.where(use[...,None],d[...,:3]-Xo@M,0); res=np.stack([nd.gaussian_filter(D[...,i],5)/np.maximum(nd.gaussian_filter(use.astype(float),5),.1) for i in range(3)],-1)
                NN=np.concatenate([N[...,:3],np.ones(sh+(1,))],-1)@M+res; g_=nd.gaussian_filter(m.astype(float),.5)[...,None]; r[...,:3]=np.clip(r[...,:3]*(1-g_)+NN*g_,0,255); ja|=z; yy,xx=np.nonzero(z); print('  ',n[-34:-12],round(c,2),q,'em',int(xx.mean()),int(yy.mean()),'px',int(m.sum()),'erro',round(float(np.median(e[z])),1),flush=True)
            if ja.any(): salva(al[:-4],r)
