# AA5: vila (portal, faixas, placas), fundo bg0100 e cena de escolha dtc_move_pic03; o AA6 reaproveita o mesmo fundo
from cen import *
N1='gs5_bg0100_01_bm_nomip'; N0='gs5_bg0100_00_bm_nomip'; PIC='dtc_move_pic03'
def suave(l,b,fundo_):
    x0,y0,x1,y1=b; q=lg(N1,l)[y0:y1,x0:x1]; f=fundo_[y0:y1,x0:x1]; L=lum(q)-lum(f); az=np.clip((q[...,2]-f[...,2])/110,0,1); m=nd.grey_closing(az,(5,3)); m=np.clip((m-.35)/.4,0,1); lb,k=nd.label(m>.3)
    if k: s=nd.sum(m>.3,lb,range(1,k+1)); m=m*nd.binary_dilation(np.isin(lb,1+np.argmax(s)),iterations=2)
    m=np.clip((nd.gaussian_filter(nd.zoom(np.pad(m,3),4,order=1),2.2)-.38)/.24,0,1); ys,xs=np.nonzero(m>.3); return m[ys.min():ys.max()+1,xs.min():xs.max()+1]
def portal(a):
    o=a.copy(); R=[(766,1088),(800,1086),(880,1090),(932,1090),(960,1122),(1110,1152),(1212,1190),(1252,1236),(1252,1290),(1120,1262),(940,1226),(764,1215)]
    P_=pol(a,R)&(a[...,3]>200); t=lambda v:(v[...,2]>v[...,0]*.80)&(lum(v)>70)
    a=limpo(N1,P_,t,6,a=a); G={}
    for k,(l,b) in dict(V=('en',(1134,1176,1199,1254)),N=('en',(776,1094,929,1212)),a=('de',(1092,1186,1121,1234)),l=('fr',(855,1128,871,1193)),e=('de',(872,1138,905,1195)),o=('fr',(879,1159,902,1206)),d=('fr',(935,1127,967,1215)),s=('de',(980,1153,1009,1212)),c=('de',(1008,1160,1035,1217)),u=('de',(905,1141,947,1198))).items(): G[k]=suave(l,b,a)
    G['C']=G['c']; G['v']=G['V']; M=np.zeros(a.shape[:2]); xh=lambda x:np.interp(x,(775,1245),(43,33)); base=lambda x:np.interp(x,(775,900,1050,1250),(1203,1214,1236,1269))
    alt=dict(V=2.0,N=2.3,C=1.85,l=1.65,d=1.75,v=1.02); lar=dict(V=1.35,N=2.0,C=1.05,l=.32,d=.72,v=.86,e=.70,a=.76,o=.70,s=.60,u=.80); x=779
    for w in ('Vale','das','Nove','Caudas'):
        for ch in w:
            h=xh(x); g=Image.fromarray((np.clip(G[ch],0,1)*255).astype('uint8')).resize((max(3,int(h*lar[ch]*.80)),int(h*alt.get(ch,1))),Image.LANCZOS); y=int(base(x+g.width/2)-g.height+(4 if ch in 'N' else 0)); s=(slice(y,y+g.height),slice(int(x),int(x)+g.width)); M[s]=np.maximum(M[s],np.array(g)/255.); x+=g.width+(-h*.14 if ch in 'VN' else h*.10)
        x+=h*.36
    print('fim x',x); M*=nd.gaussian_filter((o[...,3]>200).astype(float),.5); nuc=P_&nd.binary_erosion((o[...,2]>o[...,0]*.85)&(lum(o)>150),iterations=1)
    return pinta_(a,o,M,nuc,halo=(9,(18,14,12),.8),tex=.35,cor=None if 0 else (232,226,219))

AR=W/'ARLRDBD.TTF'
def faixas(a):
    o=a.copy(); r=pol(a,[(364,1392),(484,1385),(546,1840),(440,1850)]); cl=lambda v:(v[...,1]>v[...,0]*.62)&(v[...,3]>150)
    a=limpo(N1,r,cl,4,a=a); a=pinta_(a,o,linha(a.shape,'PROSPERIDADE!',AR,(394,1398),(476,1836),60,traco=.022),r&nd.binary_erosion(cl(o),iterations=2))
    r=pol(a,[(80,62),(130,62),(92,290),(38,280)]); o=a.copy(); cl=lambda v:(lum(v)>95)&(v[...,3]>150)
    a=limpo(N1,r,cl,3,a=a); a=pinta_(a,o,linha(a.shape,'Tofu Yokai',W/'segoeprb.ttf',(87,74),(50,278),27),r&nd.binary_erosion(cl(o)))
    r=pol(a,[(217,50),(338,72),(334,108),(214,88)]); o=a.copy(); cl=lambda v:(v[...,0]>v[...,2]*1.5)&(v[...,0]>85)
    a=limpo(N1,r,cl,3,a=a); a=pinta_(a,o,linha(a.shape,'Casa da Divindade',W/'TEMPSITC.TTF',(222,81),(332,99),17.5,traco=.03),r&nd.binary_erosion(cl(o)),cor=(178,146,44))
    r=pol(a,[(1442,1514),(1583,1510),(1583,1548),(1442,1550)]); o=a.copy(); cl=lambda v:(v[...,1]<v[...,0]*.72)
    a=limpo(N1,r,cl,3,a=a); M=np.maximum(poe(a.shape,'Macarrão',W/'comicbd.ttf',1446,1580,1529.5,11.5,ang=-1.2,alin='c'),poe(a.shape,'Rabo de Gato',W/'comicbd.ttf',1446,1580,1544.5,11.5,ang=-1.2,alin='c')); return pinta_(a,o,M,r,cor=(236,58,84))
def loja(a):
    o=a.copy(); r=pol(a,[(572,64),(745,36),(800,40),(830,66),(835,122),(576,142)]); s=o[...,0]-o[...,2]
    t=lambda v:((v[...,0]>140)&(v[...,1]<v[...,0]*.62))|((v[...,0]>170)&(v[...,1]>150))|((v[...,2]>120)&(v[...,3]>200)); a=limpo(N1,r,t,8,a=a)
    f=pol(o,[(750,62),(772,38),(790,42),(782,66),(762,80),(750,76)]); ch=nd.binary_opening(f&(o[...,0]>150)&(o[...,1]>120)&(o[...,2]<120)); ch=nd.binary_dilation(ch,iterations=1)
    F_=W/'ITCKRIST.TTF'; M=np.zeros(a.shape[:2]); M=poe(a.shape,'Lembrancınhas',F_,598,822,121,33,traco=.018,ang=-4.6); so=np.roll(M,(4,5),(0,1)); guarda(a,(slice(20,150),slice(540,900))); cola(a,nd.gaussian_filter(so,.8)*.8,(16,12,10)); d=nd.distance_transform_edt(M<.5); sh_=np.clip(lum(nd.gaussian_filter(a,(1,1,0)))/88,.62,1.0)
    lim=limpo(N1,r,t,8,a=o); sb=np.clip(lum(nd.gaussian_filter(lim,(1.5,1.5,0)))/80,.45,1.)[...,None]; cola(a,np.clip(3.2-d,0,1),np.array((250,236,226.))*(sb*.5+.5)); y=np.clip((np.arange(a.shape[0])-85)/40,0,1)[:,None,None]; cola(a,M,(np.array((232,96,66.))*(1-y)+np.array((206,58,38.))*y)*(sb*.6+.4))
    # chama do pingo do i, a mesma do original
    xs=np.nonzero(M[96:121].max(0)>.5)[0]; dx,dy=-34,10
    dx=PING-770; q=np.roll(o,(dy,dx),(0,1)); m=nd.gaussian_filter(np.roll(ch,(dy,dx),(0,1)).astype(float),.6); a[...,:3]=a[...,:3]*(1-m[...,None])+q[...,:3]*m[...,None]; return a
PING=752
def rua():
    o=en(N0); a=o.copy(); r=pol(a,[(1912,1070),(1942,1070),(1942,1236),(1934,1254),(1912,1283)]); t=lambda v:lum(v)>110; a=limpo(N0,r,t,3,a=a)
    M=np.zeros(a.shape[:2]); F_=W/'comicbd.ttf'; y=1093; esc_=nd.binary_opening((lum(a)<75)&(a[...,3]>220),iterations=2)
    for c in 'BEM-VINDO':
        f=ImageFont.truetype(str(F_),200); w=(f.getbbox(c)[2]-f.getbbox(c)[0])*15.5/(-f.getbbox('H',anchor='ls')[1])
        if c=='-': y+=1; m=pol(a,[(1920,y-15),(1929,y-15),(1929,y-12),(1920,y-12)]).astype(float); y+=9.5
        else: m=poe(a.shape,c,F_,1925-min(w,19)/2,1925+min(w,19)/2,y,15.5,alin='c'); y+=20.8
        M=np.maximum(M,m)
    a=pinta_(a,o,M*pol(a,[(1911,1068),(1943,1068),(1943,1244),(1911,1276)]),r&(lum(o)>150),cor=(240,238,232))
    r=pol(a,[(1003,1172),(1026,1178),(1013,1262),(992,1290),(978,1284),(990,1200)]); t=lambda v:(v[...,1]>108)&(v[...,0]-v[...,1]>20)&(v[...,0]>140)&(v[...,2]>120); a=limpo(N0,r,t,2,a=a); G_=W/'georgiab.ttf'
    M=np.maximum(linha(a.shape,'Doces',G_,(1010,1184),(1004,1223),10.5),linha(a.shape,'Azuki Arai',G_,(992,1204),(980,1281),10.5)); a=pinta_(a,o,M*.8,r,cor=(222,190,212))
    r=pol(a,[(1051,1174),(1072,1178),(1062,1222),(1049,1221),(1050,1206)]); t=lambda v:lum(v)<84; a=limpo(N0,r,t,3,a=a); return pinta_(a,o,linha(a.shape,'Doces',G_,(1056,1180),(1050.5,1216),10)*.8,r,cor=(88,52,42))
claro=lambda v:(lum(v)>105)&(v[...,2]>v[...,0]*.72)
verm=lambda v:(v[...,1]<v[...,0]*.62)
BX=[(730,1030,1300,1320),(1895,1050,1955,1290),(200,20,350,125),(10,20,155,320),(975,1155,1080,1295),(1425,1495,1612,1562),(545,10,890,150)]
def cena():
    o1,c1,n1=en(N1),cl(N1),ab(N1); o0,c0,n0=en(N0),cl(N0),ab(N0); d=en(PIC); E=np.arange(.42,.56,.01); I=[]
    p=lambda q,cs,cd,t,dil=2,ecc=True,E=E: I.append((q[0],q[1],q[2],acha(q[0],d,cs,cd,E,ecc),t,dil,next(b for b in BX if b[0]<=(cs[0]+cs[2])/2<=b[2] and b[1]<=(cs[1]+cs[3])/2<=b[3])))
    A1=(o1,c1,n1); A0=(o0,c0,n0)
    E2=np.arange(.44,.53,.005)
    p(A1,(770,1080,1250,1290),(150,20,430,130),claro,3,True,E2); p(A1,(1000,1100,1250,1295),(0,285,170,390),claro,3,True,E2)
    p(A0,(1902,1062,1936,1190),(480,30,512,130),claro,2,False,E2); p(A0,(1902,1062,1948,1200),(200,285,250,390),claro,2,False,E2)
    p(A1,(20,30,150,215),(122,150,240,256),lambda v:lum(v)>92,2,False)
    p(A0,(985,1160,1025,1290),(365,160,415,256),lambda v:(v[...,1]>100)&(v[...,0]-v[...,1]>12)&(v[...,2]>105),1,False); p(A0,(985,1160,1025,1290),(85,415,140,512),lambda v:(v[...,1]>100)&(v[...,0]-v[...,1]>12)&(v[...,2]>105),1,False)
    p(A1,(1432,1500,1560,1555),(440,175,512,210),lambda v:(v[...,1]<v[...,0]*.75)&(v[...,0]>150),2,'aspecto'); p(A1,(1432,1500,1608,1558),(155,425,245,465),lambda v:(v[...,1]<v[...,0]*.75)&(v[...,0]>150),2,'aspecto')
    I.append((*A1,pontos([(223.3,85.1),(333.2,81.9),(284.6,69.9),(257.1,93.5),(318.9,98.3),(334,111),(214.7,100.2)],[(214.9,107),(272.3,114.2),(248.8,106.1),(234.8,112.9),(266.9,119.2),(274.6,123.4),(210,112.4)],o1,d,(222,72,336,113)),lambda v:(v[...,0]>v[...,2]*1.3)&(v[...,0]>68),2,BX[2]))
    I.append((*A1,pontos([(777.5,42.3),(823.2,73.9),(812,110.8),(606.5,130.1),(650.4,71.1),(761,116.7),(562.6,145.9)],[(353.2,342),(379.1,357.9),(373.2,375.4),(284.7,387.5),(297.8,357.9),(349,378.8),(268.4,393.8)],o1,d,(630,72,770,125)),lambda v:((v[...,0]-v[...,2]>62)&(v[...,0]>105))|((lum(v)>125)|(lum(v)<30))&(v[...,0]>=v[...,2]),3,BX[6]))
    return d,I
if __name__=='__main__':
    import sys; k=sys.argv[1]
    if k=='atlas': sal(N1,loja(faixas(portal(en(N1)))))
    if k=='rua': sal(N0,rua())
    if k=='cena': d,I=cena(); salva(nm(PIC),leva(PIC,I))
