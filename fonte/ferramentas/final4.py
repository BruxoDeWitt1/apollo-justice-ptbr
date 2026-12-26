# AA4: leva o texto traduzido de um cenario para fotos/quadros que o mostram menor, inclinado e com gente na frente
import sys; from cen import *
def acha(o,d,cx=None,quad=None):
    """homografia o->d; cx = caixa em d; quad = quadrilatero em d (se,sd,id,ie) desentortado antes"""
    if quad is not None:
        w,h=1100,830; Q=cv2.getPerspectiveTransform(np.float32(quad),np.float32([(0,0),(w,0),(w,h),(0,h)])); r=cv2.warpPerspective(d.astype(np.float32),Q,(w,h),flags=cv2.INTER_CUBIC); return np.linalg.inv(Q)@sift(o,np.clip(r,0,255),None,4)
    x0,y0,x1,y1=cx; H=sift(o,d[y0:y1,x0:x1],None,3); return np.array([[1,0,x0],[0,1,y0],[0,0,1.]])@H
def leva2(d,f,H,ml=26,caixa_=None,viz=.55,mono=False,fora=None):
    o,n=en(f),ab(f); sh=d.shape[:2]; k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); s=max(.05,.42*(1/k-1)); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),s),H,(sh[1],sh[0]),flags=cv2.INTER_LINEAR)
    O,N=w(o)[...,:3],w(n)[...,:3]; v=w((o[...,3]>200)*1.)>.98; ch=w((np.abs(o-n).max(-1)>5)*1.)>.05; ch&=v
    if mono=='rgb':
        use=v&(d[...,3]>200); X=np.concatenate([O,np.ones(sh+(1,))],-1)
        for it in range(10): M=np.linalg.lstsq(X[use],d[...,:3][use],rcond=None)[0]; e=np.abs(X@M-d[...,:3]).max(-1); use=v&(e<max(12,np.percentile(e[v],62-2*it)))
        print('erro',np.median(e[use])); O,N=X@M,np.concatenate([N,np.ones(sh+(1,))],-1)@M
    elif mono: O=np.repeat(lum(O)[...,None],3,2); N=np.repeat(lum(N)[...,None],3,2)
    if fora: ch[fora[1]:fora[3],fora[0]:fora[2]]=0
    if caixa_: z=np.zeros(sh,bool); z[caixa_[1]:caixa_[3],caixa_[0]:caixa_[2]]=1; ch&=z; v&=z
    # ganho local por celula, robusto (a luz muda ao longo da foto)
    use=v&(d[...,3]>200); G=np.zeros((2,3)); e=np.zeros(sh)
    for it in range(8):
        G=np.stack([np.polyfit(O[...,i][use],d[...,i][use],1) for i in range(3)],1); e=np.abs(O*G[0]+G[1]-d[...,:3]).max(-1); use=v&(e<max(12,np.percentile(e[v],60-3*it)))
    ge=nd.gaussian_filter((e<ml).astype(float),2.2); ok=(ge>viz); l,q=nd.label(ch); m=ch&ok
    res=np.stack([nd.gaussian_filter(np.where(use,d[...,i]-O[...,i]*G[0,i]-G[1,i],0),12)/np.maximum(nd.gaussian_filter(use.astype(float),12),.05) for i in range(3)],-1)
    m=nd.gaussian_filter(nd.binary_dilation(m).astype(float)*ok,.7)[...,None]; r=d.copy(); r[...,:3]=np.clip(d[...,:3]*(1-m)+(N*G[0]+G[1]+res)*m,0,255); print(f,G[0].round(2),'muda',ch.sum(),'visto',(ch&ok).sum()); return r
FOTO={'A':('bg000d',(1270,450,1920,960),3),'B':('bg000f',(90,330,740,850),7),'C':('bg0028',(0,0,660,600),9),'D':(None,(1050,590,1760,1080),8)}
if 'fim' in sys.argv:
    from PIL import Image as I
    HH={}
    for k,(f,c,i) in FOTO.items():
        f=f or sys.argv[2]; HH[k]=(f,acha(en(f),en('bg_ending%02d'%i),c),c)
    for i in range(3,12):
        d=en('bg_ending%02d'%i)
        if i>3:
            a=en('bg_ending%02d'%(i-1)); q=nd.maximum_filter(np.abs(a-d).max(-1),5)<=12; d[q]=ant[q]
        for k,(f,H,c) in HH.items():
            if i==FOTO[k][2]: d=leva2(d,f,H,24,c,fora=(1050,690,1440,1080) if k=='D' else None)
        ant=d.copy(); sal('bg_ending%02d'%i,d)
if 'mason' in sys.argv:
    q=[(58,77),(613,137),(613,546),(58,628)]; H=acha(en('bg0028'),en('mason_ug03'),quad=q); print(H.round(3)); sal('mason_ug03',leva2(en('mason_ug03'),'bg0028',H,34)); sal('mason_ug03s',leva2(en('mason_ug03s'),'bg0028',H,45,mono='rgb'))
def direitos(n,Q,cor=None,box=None,F='CENTURY.TTF'):
    d=en(n); sh=d.shape; x0,y0,x1,y1=box; m=caixa(sh,box)>.5; L=lum(d); bg=nd.median_filter(L[y0-30:y1+30,x0-30:x1+30],41); z=np.zeros(sh[:2],bool); z[y0-30:y1+30,x0-30:x1+30]=(L[y0-30:y1+30,x0-30:x1+30]-bg)>4; z=nd.binary_dilation(z&m,iterations=3)
    c=np.median(d[m&(L>np.percentile(L[m&z],93))],0)[:3]; p=d[y0-30:y1+30,x0-30:x1+30,:3]; zz=z[y0-30:y1+30,x0-30:x1+30]; w=nd.gaussian_filter((~zz).astype(float),9); f=np.stack([nd.gaussian_filter(np.where(zz,0,p[...,i]),9)/np.maximum(w,1e-3) for i in range(3)],-1); g=nd.gaussian_filter(zz.astype(float),.8)[...,None]; p[...]=np.where(zz[...,None],f,p)
    t=emquad(sh,'ESG Studio Todos os direitos reservados.',str(W/F),Q,.02,.004); cola(d,t,tuple(c)); sal(n,d); print(n,c)
if 'dir' in sys.argv:
    direitos('mason_u0b',[(384,935),(1068,935),(1068,960),(384,960)],box=(376,926,1080,970)); direitos('mason_u0b',[(384,935),(1068,935),(1068,960),(384,960)],box=(376,926,1080,970))
    direitos('ug_title',[(104,535),(442,497),(442,509),(104,549)],box=(96,490,452,556)); direitos('un_title',[(61,482),(342,513),(342,525),(61,494)],box=(52,476,350,530))
if 'carta' in sys.argv:
    o,n,d=en('bg_evt33'),ab('bg_evt33'),en('d_bg09'); H=sift(o,d,None,4); sh=d.shape[:2]; w=lambda v:cv2.warpPerspective(v.astype(np.float32),H,(sh[1],sh[0]),flags=cv2.INTER_LINEAR)
    def tinta(v): L=lum(v); p=nd.grey_closing(L,(25,25)); return np.clip((p-L-12)/120,0,1)*caixa(L.shape+(4,),(560,190,1570,1180))
    B=np.zeros(sh); a0,a1=w(tinta(o)),w(tinta(n)); fund=np.stack([nd.median_filter(nd.grey_closing(d[...,i],(21,21)),9) for i in range(3)],-1); L=lum(d); ink=(lum(fund)-L)>14; z=nd.binary_dilation(ink&nd.binary_dilation(a0>.05,iterations=9),iterations=3); g=nd.gaussian_filter(z.astype(float),1)[...,None]
    c=np.median(d[a0>.9*a0.max()],0)[:3]; print(c,a0.max(),a1.max()); r=d.copy(); r[...,:3]=d[...,:3]*(1-g)+fund*g; a1=np.clip(a1/np.percentile(a1[a1>.3],80),0,1)[...,None]; r[...,:3]=r[...,:3]*(1-a1)+c*a1; sal('d_bg09',r)
