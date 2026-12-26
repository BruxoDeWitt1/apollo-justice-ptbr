# AA6: cartaz do Pol Itico, parede do porao, dirigivel, objetos do camarim (moeda, racao, cartoes, roteiro) e cenas de escolha
from fundo7 import *; import sys
from teatro6 import troca,rec
from tv6 import apaga
import cartazes6 as c6
SG=W/'segoepr.ttf'; SB=W/'segoeprb.ttf'
def cartaz():
    n='gs6_bg0413_01_bm_nomip'; a=en(n); o=a.copy(); sh=a.shape
    r=caixa(sh,(1203,297,1400,332)); red=np.median(a[294:298,1210:1390,:3],(0,1)); t=nd.binary_dilation(r&(o[...,1]>105)&(o[...,0]>150),iterations=2)&r; cab=nd.binary_dilation(nd.binary_opening((lum(o)<92),iterations=2),iterations=2)&caixa(sh,(1284,318,1330,345)); a[t&~cab,:3]=red; a[r&~cab&(o[...,0]>120)&(o[...,1]>95)]=np.append(red,255)
    b=caixa(sh,(1254,497,1396,544)); az=np.median(a[543:545,1262:1390,:3],(0,1)); t=nd.binary_dilation(b&(lum(o)>lum(az[None,None])[0,0]+14),iterations=2)&b; a[t,:3]=az; guarda(a)
    M=emquad(sh,'POL ÍTICO',W/'arialbd.ttf',[(1209,303),(1393,303),(1393,327),(1209,327)],traco=.03,esp=.02)*~cab; cola(a,M,(255,255,255)); G=W/'GOTHIC.TTF'
    cola(a,emquad(sh,'RESGATE',G,[(1263,501),(1382,501),(1382,521),(1263,521)],traco=.022),(250,250,255)); cola(a,emquad(sh,'A GLÓRIA DE KURAIN',G,[(1263,530),(1389,530),(1389,540.5),(1263,540.5)],traco=.022),(246,248,255)); sal(n,a)
T_=('Um dia eu também','vou estourar!','Vocês vão ver','só!')
def parede(n,reg,L,cap,k,cor):
    a=en(n); r=pol(a,reg); g=nd.grey_closing(a[...,:3],(k,k,1)); z=nd.binary_dilation(r&((lum(g)-lum(a))>3.2),iterations=2)&r; preenche(a,z); guarda(a); M=np.zeros(a.shape[:2])
    for t,(O,X),c in zip(T_,L,cap): M=np.maximum(M,linha(a.shape,t,SB,O,X,c))
    cola(a,M*.92,cor); sal(n,a)
def dirig():
    n='gs6_moorage01_bm_nomip'; a=en(n); sh=a.shape; az=lambda v:(v[...,2]>v[...,0]+42)&(v[...,2]>v[...,1]+22)
    r=pol(a,[(966,260),(1000,262),(1410,495),(1410,570),(1200,460),(960,345)]); a,_=fundo(n,r,az,5,a); guarda(a)
    M=faixa(sh,'CAPELA VOADORA',W/'CENSCBK.TTF',(976,1396),[(981,272),(1176,381),(1392,506)],[(972,333),(1204,441),(1394,551)],esp=.05,traco=.012); cola(a,M,(8,62,150))
    q=pol(a,[(836,221),(925,246),(914,284),(832,260)]); cb=tuple(np.median(a[q&(a[...,0]<60)&(a[...,2]>100)][:,:3],0)); print(cb); preenche(a,nd.binary_dilation(q&(lum(a)>lum(np.array(cb)[None,None])[0,0]+18),iterations=3)&q); c6.lat(a,(842.5,250),(911,273.5),26,cb)
    p=pol(a,[(1648,1347),(1740,1353),(1738,1378),(1645,1369)]); z=nd.binary_dilation(p&(lum(a)<175),iterations=2)&p; preenche(a,z); guarda(a); cola(a,linha(sh,'Parque Engrenelli',SB,(1650,1363.3),(1734,1371.6),6.6),(46,34,28)); sal(n,a)
def moeda(a):
    sh=a.shape; cx,cy=660.31,307.66; f=np.radians(-61.58); R=np.array([[np.cos(f),-np.sin(f)],[np.sin(f),np.cos(f)]]); K=R@np.diag([1/152.67,1/134.74])@R.T
    def pol_(X,Y): u=K[0,0]*(X-cx)+K[0,1]*(Y-cy); v=-(K[1,0]*(X-cx)+K[1,1]*(Y-cy)); return np.hypot(u,v),np.degrees(np.arctan2(v,u))
    Y,X=np.mgrid[:sh[0],:sh[1]].astype(float); r,th=pol_(X,Y); anel=(r>.66)&(r<.965)&~((np.hypot(X-549,Y-300)<8)|(np.hypot(X-777,Y-300)<8)); L=lum(a).astype(float)
    prot=pol(a,[(696,262),(720,238),(731,217),(735,217),(752,270),(720,290)])|pol(a,[(655,380),(700,370),(712,395),(690,413.5),(668,413.5),(655,408)])|pol(a,[(618,215),(645,201),(700,198),(712,250),(618,250)])|pol(a,[(580,235),(597,240),(610,270),(585,290)])
    base_=nd.median_filter(np.where(anel|(r<=1),L,L[anel].mean()),31); m=nd.binary_dilation(anel&~prot&(np.abs(L-base_)>5),iterations=3)&anel&~prot; preenche(a,m); g_=nd.gaussian_filter
    for c in range(3): q=a[...,c].astype(float); w=(anel&~prot).astype(float); a[...,c]=np.where(m,g_(q*w,2)/np.maximum(g_(w,2),1e-3),q)
    guarda(a)
    def arco(t,a0,a1,r0,r1,f=W/'ARLRDBD.TTF'):
        m,(x0,y0,x1,y1)=cartao(t,f,.12,0); M=np.array(m).astype(np.float32)/255; n=4; Y,X=np.mgrid[140*n:475*n,505*n:810*n]; r,th=pol_((X+.5)/n-.5,(Y+.5)/n-.5); s=(th-a0)/(a1-a0); q=(r-r0)/(r1-r0)
        c=cv2.remap(cv2.GaussianBlur(M,(0,0),1.2),(x0+s*(x1-x0)).astype(np.float32),(y1-q*(y1-y0)).astype(np.float32),cv2.INTER_LINEAR); Z=np.zeros(sh[:2]); Z[140:475,505:810]=c.reshape(335,n,305,n).mean((1,3)); return Z
    M=np.maximum(arco('O GRANDE MR. ÉRIO',153,27,.765,.915),arco('CINCO MIL CENTAVOS',-163,-17,.925,.775)); g=nd.gaussian_filter
    so=np.clip(g(np.roll(M,(2,2),(0,1)),.7)-M*.0,0,1)*(1-M); lu=np.clip(g(np.roll(M,(-1,-2),(0,1)),.6),0,1)*(1-M)
    a[...,:3]*=1-.62*so[...,None]; a[...,:3]=np.clip(a[...,:3]+lu[...,None]*26,0,255); a[...,:3]=np.clip(a[...,:3]*(1+.13*M[...,None])+8*M[...,None],0,255)
def camarim():
    n='gs6_bg0113_01_bm_nomip'; a=en(n); sh=a.shape; moeda(a)
    r=pol(a,[(598,1366),(652,1350),(662,1372),(612,1404)]); lar=(a[...,0]>205)&(a[...,1]<175); esc=nd.binary_dilation(r&(lum(a)<98)&~lar,iterations=2)&r&~nd.binary_dilation(lar,iterations=1); preenche(a,esc); guarda(a); lar=(a[...,0]>198)&(a[...,2]<75)&(a[...,1]<168); M=np.maximum(linha(sh,'Ração de',SB,(603,1373),(650,1361),8),linha(sh,'coelho',SB,(607,1385.5),(637,1378),8)); cola(a,M*~nd.binary_dilation(lar,iterations=2)*.95,(52,38,14))
    r=pol(a,[(1532,27),(1600,24),(1602,52),(1534,57)]); apaga(a,[(1532,27),(1600,24),(1602,52),(1534,57)],lambda v:lum(v)<176,2); guarda(a); cola(a,linha(sh,'Para Trucy',SG,(1535,46),(1599,43),9.2,traco=.03),(66,50,28))
    r=pol(a,[(1264,304),(1337,271),(1357,309),(1276,344)]); z=nd.binary_dilation(r&(a[...,:3].min(-1)<236),iterations=2)&r; preenche(a,z); guarda(a); cola(a,linha(sh,'Parabéns',SG,(1274,307),(1324,287),10,traco=.03),(228,70,70)); cola(a,linha(sh,'Fräulein Wright',SG,(1273,331),(1351,300),8.6,traco=.03),(46,44,34))
    apaga(a,[(1811,50),(1880,27),(1900,38),(1880,52),(1845,58),(1822,70),(1812,62)],lambda v:lum(v)<138,2); guarda(a); BC=W/'BERNHC.TTF'; cola(a,np.maximum(linha(sh,'Trucy na',BC,(1819,51),(1849,41.5),6.5,traco=.02),linha(sh,'Terra dos Gramarye',BC,(1817,65),(1897,38.5),11,traco=.02)),(24,32,52)); sal(n,a)
def pic():
    n='dtc_move_bg0113_0'; d=ab(n); D0=en(n); T1='gs6_bg0113_01_bm_nomip'; o,t=en(T1),ab(T1); E=np.arange(.3,.5,.01)
    for cs,cd in (((1235,255,1370,345),(440,70,512,125)),((1235,255,1370,345),(150,325,240,375)),((545,1300,672,1412),(285,105,335,155)),((545,1300,672,1412),(0,360,60,412)),((1500,0,1660,120),(240,285,315,350)),((1790,10,1960,110),(235,470,340,512))):
        H=acha(rec(o,cs),D0,cs,cd,E,'aspecto'); d=troca(d,rec(o,cs),rec(t,cs),H)
    sal(n,d)
if __name__=='__main__': {'cartaz':cartaz,'p1':lambda:parede('gs6_under00_bm_nomip',[(392,1020),(470,990),(585,925),(608,960),(609,1085),(530,1128),(470,1106),(440,1066),(392,1044)],[((402,1034),(576,968)),((420,1066),(600,1000)),((450,1097),(604,1041)),((520,1112),(556,1098))],(16,16,16,16),13,(7,12,14)),
 'p2':lambda:parede('dtc_move_bg0114_0',[(93,36),(119,25.5),(121,17),(140,10),(166,0),(199,0),(199,66),(160,87),(128.5,87),(128.5,62),(116,57),(93,44)],[((95.5,41.5),(181,10)),((104,56),(194,24)),((126,70),(195,44)),((152,79),(170,72))],(7.4,7.4,7.4,7.4),7,(6,10,12)),'dirig':dirig,'camarim':camarim,'pic':pic}[sys.argv[1]]()
