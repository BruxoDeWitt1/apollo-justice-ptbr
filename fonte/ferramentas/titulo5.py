# AA5: imagens do menu de titulo (taverna, bone e centro espacial)
from cen import *; from poster5 import g_; import sys
import espaco5
AR=W/'arialbd.ttf'
def rec(o,b): k=np.zeros(o.shape[:2],bool); k[b[1]:b[3],b[0]:b[2]]=1; return np.where(k[...,None],o,0)
def ajusta(d,o,c,H,reg,med):
    """troca reg pela arte c (o alinhada por H), com ganho medido so em med"""
    sh=(d.shape[1],d.shape[0]); k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); s=max(.05,.42*(1/k-1)); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),s),H,sh,flags=cv2.INTER_CUBIC)[...,:3]; O,C=w(o),w(c); G=[]
    for q in range(3):
        u=med.copy()
        for _ in range(4): p=np.polyfit(O[...,q][u],d[...,q][u],1); e=np.abs(np.polyval(p,O[...,q])-d[...,q]); u=med&(e<max(10,np.percentile(e[med],75)))
        G.append(p)
    G=np.array(G).T; print('ajusta',G.round(2),'erro %.1f'%np.abs(O*G[0]+G[1]-d[...,:3])[med].mean()); ch=nd.binary_dilation(np.abs(O-C).max(-1)>3,iterations=2)&reg; m=nd.gaussian_filter(ch.astype(float),.7)[...,None]; d=d.copy(); d[...,:3]=np.clip(d[...,:3]*(1-m)+(C*G[0]+G[1])*m,0,255); return d
def t2():
    n='ios_title_wallpaper02'; d=en(n); D0=d.copy(); T0='gs5_bg0203_00_bm_nomip'; o,c=en(T0),ab(T0); c=cl(T0); sh=d.shape; H=acha(o,d,(790,810,1240,900),(1620,140,1890,240),np.arange(.47,.56,.005),'aspecto'); d=ajusta(d,o,c,H,caixa(sh,(1640,168,1862,212)),caixa(sh,(1640,166,1780,215)))
    M=faixa(sh,'TAVERNA DO PERIGO',W/'ROCCB___.TTF',(1637,1868),[(1637,172),(1748,193),(1868,175)],[(1637,193),(1748,215.5),(1868,196)],esp=.05); d=pinta_(d,D0,M*.95,caixa(sh,(1642,172,1770,214))&(D0[...,0]>D0[...,2]*2.2)&(D0[...,0]>95),tex=.5)
    v=lambda x,y:(x/3+1610,y/3+130); oc=pol(d,[v(*p) for p in ((470,120),(545,120),(560,150),(640,140),(730,60),(930,0),(930,72),(800,120),(690,150),(610,185),(545,175))]); oc&=lum(D0)>75; k=nd.gaussian_filter(nd.binary_dilation(oc).astype(float),.5)[...,None]; d=d*(1-k)+D0*k
    # bone
    sh=d.shape; w=lambda x,y:((x-934)/3.72+1400,y/3.72); r=pol(d,[w(*p) for p in ((1284,66),(1345,60),(1440,80),(1500,120),(1530,165),(1538,205),(1532,228),(1440,196),(1296,184))]); t=nd.binary_dilation(r&(lum(d)<168),iterations=2)&r; preenche(d,t)
    M=np.maximum(emquad(sh,'Aquário',AR,[w(1300,72),w(1498,122),w(1500,158),w(1300,112)],traco=.01),emquad(sh,'Vento em Popa',AR,[w(1290,137),w(1516,187),w(1521,213),w(1290,170)],traco=.01)); cola(d,M*r,(24,24,28)); salva(nm(n),d)
def t4():
    n='ios_title_wallpaper04'; d=en(n); D0=d.copy(); P2=espaco5.P2; o,c=en(P2),ab(P2); H=sift(o,rec(d,(610,60,880,235))); z=ajusta(d,o,c,H,caixa(d.shape,(600,160,880,250)),caixa(d.shape,(690,180,828,215))); v=lambda x,y:(x/2.735+560,(y-450)/2.735+60)
    viz=pol(d,[v(*p) for p in ((240,560),(790,560),(775,690),(790,760),(830,808),(795,845),(808,884),(690,905),(640,925),(540,922),(420,905),(370,880),(296,830))]); k=nd.gaussian_filter(viz.astype(float),.6)[...,None]; salva(nm(n),d*(1-k)+z*k)
{'2':t2,'4':t4}[sys.argv[1]]()
