# fita policial do portao do parque (bg000b/c) e assinatura no desenho do encerramento
import sys; from cen import *; from pinta import preenche
AB=str(W/'arial.ttf'); T='POLÍCIA NÃO ULTRAPASSE'
# (texto, (x0,x1) do texto novo, topo, base, (x0,x1) a apagar)
L=[('POLÍCIA NÃO UL',(2399,2540),[(2397,935.3),(2466,950.5),(2538,962)],[(2397,945.5),(2466,964),(2538,977)],(2392,2539)),
 (T,(2598,2838),[(2597,959),(2717,945.3),(2837,932)],[(2597,973.3),(2717,959.7),(2837,946)],(2590,2842)),
 ('NÃO ULTRAPASSE',(2573,2690),[(2571,1014.5),(2618,1031),(2690,1048.5)],[(2571,1024.5),(2618,1041.5),(2690,1057)],(2553,2672)),
 ('POLÍCIA',(2757,2812),[(2755,1057.5),(2828,1061.5)],[(2755,1065),(2828,1067.5)],(2750,2832)),
 ('NÃO',(2878,2898),[(2878,831),(2898,827.5)],[(2878,843),(2898,839.5)],(2874,2902)),('ULTRAPASSE',(2906,2999),[(2904,828),(2950,836.5),(2999,844)],[(2904,840),(2950,849.5),(2999,858.5)],(2902,3003)),
 (T,(3066,3330),[(3065,853.7),(3196,864.5),(3330,879.8)],[(3065,866.5),(3196,880),(3330,896.2)],(3060,3334)),
 (T,(2929,3192),[(2928,1004),(3192,967.4)],[(2928,1019),(3192,980.7)],(2922,3198)),
 ('ULTRAPASSE',(3532,3646),[(3530,891),(3646,865)],[(3530,905),(3646,878.7)],(3484,3650)),
 ('NÃO ULTRAPASSE',(3533,3696),[(3530,906.5),(3696,915.8)],[(3530,921.5),(3696,930.8)],(3484,3700))]
def fita(n):
    o=en(n); a=ab(n); sh=a.shape; Y,X=np.mgrid[:sh[0],:sh[1]]; R,G,B_=o[...,0],o[...,1],o[...,2]; tp=(R>90)&(R-B_>45)&(R>G*.86)&(G-B_>12); tp=nd.binary_closing(tp,iterations=2)
    r=a.copy(); r[780:1080,2340:3790]=o[780:1080,2340:3790]; M=[]
    for t,xx,tpo,bs,ap in L:
        f=np.poly1d(np.polyfit(*zip(*tpo),min(2,len(tpo)-1))); g=np.poly1d(np.polyfit(*zip(*bs),min(2,len(bs)-1))); z=(X>=ap[0])&(X<=ap[1])&(Y>=f(X)-1.6)&(Y<=g(X)+1.6)&tp; q=np.zeros(sh[:2]); y0,y1=int(min(v[1] for v in tpo))-30,int(max(v[1] for v in bs))+30; J=(slice(y0,y1),slice(ap[0]-30,ap[1]+30)); mx=nd.maximum_filter(np.where(tp[J],G[J],0),9); let=z[J]&(mx-G[J]>7); 
        if let.sum()<25: continue
        c=np.median(o[J][let&(mx-G[J]>.75*np.percentile((mx-G[J])[let],90))],0)[:3]; lt=nd.binary_dilation(let,iterations=2)&((Y>=f(X)-1.1)&(Y<=g(X)+1.1)&(X>=ap[0]-1)&(X<=ap[1]+1)&tp)[J]; D=(Y>=f(X)-.8)&(Y<=g(X)+.8)&(X>=ap[0]-12)&(X<=ap[1]+12)&tp; L_=o[J][...,1]; bom=D[J]&~lt&(mx-G[J]<5); alto=np.median(o[J][bom],0)[:3] if bom.sum()>20 else np.percentile(o[J][z[J]],88,0)[:3]
        P0=.02; w=nd.gaussian_filter(bom*1.,5)+P0*.2; b=r[J].copy()
        for k in range(3): b[...,k]=np.where(lt,(nd.gaussian_filter(np.where(bom,o[J][...,k],0).astype(float),5)+P0*.2*alto[k])/w,b[...,k])
        m_=nd.gaussian_filter(lt*1.,.5)[...,None]; r[J]=r[J]*(1-m_)+b*m_; M.append((t,xx,tpo,bs,c))
    for t,xx,tpo,bs,c in M:
        m=faixa(sh,t,AB,xx,tpo,bs,.03,.012)*nd.gaussian_filter(nd.binary_erosion(tp).astype(float),.6); cola(r,m*.92,c)
    sal(n,r); print(n)
def assina():
    n='bg_ending11'; a=ab(n); m=np.zeros(a.shape[:2],bool); m[865:882,214:257]=1; pap=np.median(a[868:872,212:217,:3].reshape(-1,3),0) if 0 else np.median(a[880:884,232:240,:3].reshape(-1,3),0); m&=lum(a)<lum(pap[None,None])[0,0]-6; a[nd.binary_dilation(m)&(np.mgrid[:a.shape[0],:a.shape[1]][0]>863)&(np.mgrid[:a.shape[0],:a.shape[1]][1]<258),:3]=pap; t=linha(a.shape,'Falsetti',str(W/'MISTRAL.TTF'),(219,878.5),(254,876),8.5,0,.004); cola(a,t*.95,(98,66,40)); sal(n,a); print('assinatura',pap)
if __name__=='__main__':
    for v in sys.argv[1:]: assina() if v=='assina' else fita(v)
    if 'bg000c' in sys.argv:   # moto na frente: usa a fita ja pronta da imagem sem moto
        ob,oc,b,c=en('bg000b'),en('bg000c'),ab('bg000b'),ab('bg000c'); d=np.abs(ob-oc)[...,:3].max(-1)>7; d=nd.binary_opening(d,iterations=1); l_,_n=nd.label(d); d=(np.bincount(l_.ravel())>3000)[l_]&(l_>0); d=nd.binary_dilation(d,iterations=2)
        J=(slice(780,1080),slice(2340,3380)); m=nd.gaussian_filter(d.astype(float),.6)[J][...,None]; g=lambda v:nd.gaussian_filter(v[J][...,:3].astype(float),(3,3,0)); q=np.clip(g(oc)/np.maximum(g(ob),1),0,1.1); som=b[J][...,:3]*q
        R,G,B_=oc[J][...,0],oc[J][...,1],oc[J][...,2]; X=np.mgrid[:R.shape[0],:R.shape[1]][1]+2340; t=((((X>3200)&(X<3290))|((X>2796)&(X<2862)))&(R>75)&(R-B_>40)&(R>G*.86)&(R<G*1.35)); t=nd.binary_closing(t,np.ones((3,3)),iterations=2)[...,None]; t=nd.gaussian_filter(t.astype(float),(.6,.6,0)); fr=oc[J][...,:3]*(1-t)+som*t
        c[J]=np.concatenate([b[J][...,:3]*(1-m)+fr*m,c[J][...,3:]],-1); sal('bg000c',c)
