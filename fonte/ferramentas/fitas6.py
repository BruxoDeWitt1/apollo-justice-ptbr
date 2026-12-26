# AA6: fitas REPOSSESSED -> PENHORADO (bg0115 e cena de escolha). uso: fitas6.py atlas|porta|pic
from fundo7 import *; import sys
verm=lambda v:(v[...,0]>62)&(v[...,0]>v[...,1]*1.35)&(v[...,0]>v[...,2]*1.35)
FT=W/'ROCCB___.TTF'; TX='PENHORADO'
def tira(sh,t,pts,h,esp=.0):
    """texto ao longo de uma linha quebrada suave; devolve mascara do texto e da faixa"""
    m,(a0,b0,a1,b1)=cartao(t,FT,esp,.012); p=np.array(pts,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; L=d[-1]; s=np.linspace(-.06,1.06,220)*L
    if len(p)==2: q=p[0]+(p[1]-p[0])*(s/L)[:,None]
    else:
        q=np.stack([np.interp(s,d,p[:,k]) for k in (0,1)],-1); lo=s<0; hi=s>L; q[lo]=p[0]+(p[1]-p[0])*(s[lo]/d[1])[:,None]; q[hi]=p[-1]+(p[-1]-p[-2])*((s[hi]-L)/(L-d[-2]))[:,None]; q=nd.gaussian_filter1d(q,10,axis=0,mode='nearest') if 1 else q
    e=np.gradient(q,axis=0); e/=np.hypot(*e.T)[:,None]; u=np.stack([e[:,1],-e[:,0]],-1)  # 'u' aponta para o alto da letra
    from scipy.spatial import cKDTree
    k=cKDTree(q); h0=h;y0,y1=int(max(0,q[:,1].min()-h)),int(min(sh[0],q[:,1].max()+h)); x0,x1=int(max(0,q[:,0].min()-h)),int(min(sh[1],q[:,0].max()+h)); Z=np.zeros(sh[:2]); R=np.zeros(sh[:2],bool)
    if y1<=y0 or x1<=x0: return Z,R
    n=4; Y,X=np.mgrid[y0*n:y1*n,x0*n:x1*n]; X=(X+.5)/n-.5; Y=(Y+.5)/n-.5; P_=np.c_[X.ravel(),Y.ravel()]; _,i=k.query(P_); v=P_-q[i]; a=s[i]+(v*e[i]).sum(1); b=(v*u[i]).sum(1)
    M=np.array(m).astype(np.float32)/255; tx=a0+a/L*(a1-a0); ty=(b0+b1)/2-b/h*(b1-b0); c=cv2.remap(cv2.GaussianBlur(M,(0,0),max(.1,(b1-b0)/h/n*.4)),tx.reshape(X.shape).astype(np.float32),ty.reshape(X.shape).astype(np.float32),cv2.INTER_LINEAR); c=np.clip(c,0,1).reshape(y1-y0,n,x1-x0,n).mean((1,3)); Z[y0:y1,x0:x1]=c
    r=((np.abs(b)<h*.98)&(a>-.09*L-4)&(a<1.09*L+4)).reshape(X.shape)[n//2::n,n//2::n]; R[y0:y1,x0:x1]=r; return Z,R
def faz(n,fitas):
    a=en(n); ls,A=pilha(base(nm(n))); A=A.astype(np.float32); L=lum(A); c=np.take_along_axis(A,L.argsort(0)[-2][None,...,None],0)[0].astype(float); o=a.copy(); jp=np.zeros(a.shape[:2],bool); T=[]
    for pts,h,*tapa in fitas:
        Z,R=tira(a.shape,TX,pts,h)
        for t in tapa: q=pol(a,t); Z=Z*~q; R&=~q
        T.append((Z,R)); ink=R&(lum(c)-lum(o)>9)&(c[...,3]>150); ink=nd.binary_dilation(ink,iterations=1)&R; w=nd.gaussian_filter(ink.astype(float),.6)[...,None]; w=np.where(ink[...,None],1,w); a[...,:3]=a[...,:3]*(1-w)+c[...,:3]*w
    guarda(a); lim=a.copy(); fita=nd.binary_closing(verm(lim)&(lim[...,3]>150),iterations=4)
    for (Z,R),(pts,h,*_) in zip(T,fitas):
        nuc=R&(lum(lim)-lum(o)>.35*lum(lim))&fita; 
        g=np.array([np.percentile((o[...,q][nuc]+1)/(lim[...,q][nuc]+1),35) for q in range(3)]) if nuc.sum()>15 else np.array([.15]*3); m=(Z*nd.gaussian_filter((R&fita).astype(float),.7))[...,None]; a[...,:3]*=1-m*(1-np.minimum(g,.8))
    sal(n,a)
ATLAS=[([(172,198),(210,60)],30),([(464,143),(520,177),(572,203)],31),([(763,213),(830,64)],30),([(1145,177),(1287,143)],40),([(990,392),(1085,312)],26),([(1290,392),(1336,497)],26),([(1590,168),(1640,303)],36),([(1497,400),(1571,298)],31),([(1840,310),(1844,448)],36),([(549,428),(549,537)],34),([(1146,640),(1146,763)],32),([(1226,620),(1226,765)],36),([(765,825),(800,785),(826,738)],30),([(1400,735),(1437,840)],25),([(127,875),(248,950)],40),([(1732,1008),(1833,952)],33),([(1628,961),(1580,1050)],34),([(478,968),(490,1105)],36),([(693,1003),(753,1122)],33),([(157,1367),(213,1545)],44),([(452,1555),(490,1415)],30),([(864,1545),(885,1620),(918,1725)],30),([(1290,1655),(1365,1507)],42),([(1300,1505),(1425,1655)],36,[(1325,1492),(1398,1500),(1350,1652),(1255,1668)],[(1255,1540),(1311,1503),(1311,1480),(1250,1480)]),([(685,1722),(790,1825)],36),([(903,1922),(925,1870),(988,1842)],31),([(513,1819),(595,1929)],38),([(1345,1172),(1370,1192),(1392,1262)],33),([(1683,1348),(1692,1490)],36),([(1928,1375),(1985,1484)],28),([(1925,1810),(1985,1668)],34)]
d=lambda p,h,*t:([(x/3-1/3,y/3-1/3) for x,y in p],h/3,*[[(x/3,y/3) for x,y in q] for q in t])
cima=[(-9,-9),(1545,-9),(1545,768),(-9,768)]; baixo=[(-9,768),(1545,768),(1545,1545),(-9,1545)]
PIC_=[(0,[(262,60),(292,-90)],40),(0,[(665,-65),(850,42)],44),(0,[(797,248),(886,55)],40),(0,[(200,155),(375,255)],52),(0,[(1068,295),(1120,238),(1165,165)],42),(0,[(670,275),(668,428)],46),(0,[(1255,-17),(1275,159)],42),(0,[(1383,-67),(1385,143)],46),(0,[(903,365),(998,535)],46),(0,[(1480,405),(1425,535)],46),(0,[(530,755),(588,560)],42),(0,[(90,625),(240,770)],48),(0,[(250,810),(282,748),(382,702)],42),(0,[(1492,640),(1530,830)],48),
 (1,[(415,751),(435,927)],42),(1,[(543,701),(547,911)],46),(1,[(228,1063),(280,1006),(325,933)],42),(1,[(63,1133),(158,1303)],46),(1,[(640,1173),(585,1303)],46),(1,[(812,1243),(965,1155)],46),(1,[(1030,1040),(1145,890)],44),(1,[(1168,726),(1262,902)],50),(1,[(775,722),(925,832)],46),(1,[(703,850),(750,1008)],36),(1,[(1443,958),(1447,1155)],52),(1,[(1052,1205),(1140,1370)],42),(1,[(650,1318),(692,1347),(728,1450)],46),(1,[(672,1425),(688,1625)],48),(1,[(1060,1565),(1146,1362)],48),(1,[(-43,1016),(45,818)],40),(1,[(293,1729),(400,1515)],58)]
PIC=[d(p,h,baixo if k==0 else cima) for k,p,h in PIC_]
if __name__=='__main__': {'atlas':lambda:faz('gs6_bg0115_01_bm_nomip',ATLAS),'porta':lambda:faz('gs6_bg0115_00_bm_nomip',[([(1328,780),(1415,875)],32)]),'pic':lambda:faz('dtc_move_bg0115_0',PIC)}[sys.argv[1]]()
