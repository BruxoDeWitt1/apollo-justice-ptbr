# AA5: posteres e panfletos (Milagre da HAT-1, Show Bucaneiro, Incrivel Nove-Caudas)
from fundo7 import *
from PIL import ImageDraw
import sys
BD=lambda f:W/f
def T(a,M,cor,b=()):
    for r,c in b: cola(a,nd.gaussian_filter(borda(M,r),.5),c)
    return cola(a,M,cor)
def g_(a,b): guarda(a,(slice(b[1],b[3]),slice(b[0],b[2])))
def deg(a,M,V,b=()):
    """letra com degrade vertical: V=[(y,cor)...]"""
    for r,c in b: cola(a,nd.gaussian_filter(borda(M,r),.5),c)
    y=np.arange(a.shape[0]); C=np.stack([np.interp(y,[v[0] for v in V],[v[1][k] for v in V]) for k in range(3)],-1)[:,None]; m=M[...,None]; a[...,:3]=a[...,:3]*(1-m)+C*m; return a
def hat():
    n='event4_01_0'; a=en(n); sh=a.shape; o=a.copy(); cl_=lambda v:lum(v)>130
    a=limpo(n,pol(a,(985,120,1940,280)),cl_,11,a=a); a=limpo(n,pol(a,(200,1080,1940,1150)),cl_,11,a=a)
    a,_=fundo(n,pol(a,(330,600,1945,1000)),lambda v:(v[...,2]>245)&(v[...,1]>150),13,a); g_(a,(150,100,2000,1160)); PR=(0,4,16)
    BB,BC=W/'BOD_BLAR.TTF',W/'BOD_PSTC.TTF'; az=[(700,(214,246,255)),(905,(74,160,255))]; cl_1=[(600,(226,253,255)),(910,(222,252,255))]
    M=linha(sh,'O',W/'BOD_B.TTF',(354,916),(462,916),104); deg(a,M,cl_1,[(8,PR)])
    M=linha(sh,'MILAGRE',BC,(492,916),(1128,916),204,traco=.0); deg(a,M,az,[(8,PR)])
    M=linha(sh,'da',W/'BOD_B.TTF',(1160,916),(1272,916),104); deg(a,M,cl_1,[(8,PR)])
    M=np.maximum(linha(sh,'HAT',W/'BOD_B.TTF',(1306,916),(1692,916),150,traco=.012),linha(sh,'1',W/'BOD_B.TTF',(1815,916),(1922,916),246)); M=np.maximum(M,caixa(sh,(1708,838,1800,852)).astype(float)); deg(a,M,cl_1,[(8,PR)])
    F_=F/'msunghk-xbold.otf'; F_=W/'BOD_B.TTF'; B_=[(6,(22,40,150))]; br=(250,252,255); C7=W/'CENTURY.TTF'
    f=lambda t,x0,x1,b,c,al: T(a,poe(sh,t,C7,x0,x1,b,c,traco=.05,alin=al,esp=.012),br,B_)
    f('A esperança da humanidade.',1000,1920,186,40,'d'); f('"Eu preciso voltar vivo!"',1000,1920,262,40,'d'); f('Um documentário comovente e eletrizante, em 3D.',352,1500,976,27,'e'); f('Embarque numa odisseia espacial cativante, de tirar o fôlego.',215,1925,1130,31,'d'); salva_(n,a)
def salva_(n,a): sal(n,a)
def show():
    n='event2_01_0'; a=en(n); sh=a.shape; o=a.copy(); lar=lambda v:((v[...,0]>225)&(v[...,1]>95)&(v[...,1]<175)&(v[...,2]<70))|((v[...,0]>190)&(v[...,1]<45)&(v[...,2]>25)&(v[...,2]<95))
    # faixa amarela
    r=pol(a,[(245,255),(300,232),(880,128),(895,135),(895,200),(560,262),(420,300),(250,312)]); lil=lambda v:(v[...,2]>v[...,1]+25)|(v[...,:3].min(-1)>150); q=nd.binary_dilation(lil(a)&r,iterations=3)&~((lum(a)<70)); preenche(a,q&r)
    lar=lambda v:((v[...,0]>225)&(v[...,1]>95)&(v[...,1]<160)&(v[...,2]<60))|((v[...,0]>195)&(v[...,1]<30)&(v[...,2]>20)&(v[...,2]<62))
    a,_=fundo(n,pol(a,[(730,330),(1690,170),(1980,190),(1980,470),(930,640),(720,540)]),lar,14,a); a,_=fundo(n,pol(a,[(225,960),(1290,780),(1330,840),(1330,1010),(250,1190),(215,1080)]),lambda v:v[...,:3].min(-1)>240,18,a)
    a,_=fundo(n,pol(a,(1480,1060,1975,1170)),lambda v:(v[...,2]>v[...,0]+45)&(v[...,1]>75)&(v[...,2]>120),11,a); g_(a,(200,80,2000,1200)); e=np.array((.985,-.17)); P_=(4,3,2)
    d=lambda x,y,L:((x,y),(x+L,y-L*.1745))
    M=linha(sh,'Um show totalmente inédito!',W/'BOD_R.TTF',(262,297),(872,190),39,traco=.045); T(a,M,(122,72,226),[(5.5,(255,255,255))])
    G=F/'mstiffheihk-bold.otf'; G=W/'GOTHICB.TTF'
    def lin(x,y,ps,cap,cor2=None):
        for t,c in ps:
            L=ImageFont.truetype(str(FN),200); w=(L.getlength(t))*cap/(-L.getbbox('H',anchor='ls')[1])+cap*.012*len(t)*0; O,X=d(x,y,w); M_.append((linha(sh,t,FN,O,X,cap,traco=.022),c)); x+=w+cap*.42; y-=(w+cap*.42)*.1745
        return x
    FN=W/'ARLRDBD.TTF'; M_=[]; LA,VE=(255,126,0),(222,0,42)
    print(lin(782,398,[('A Capitã Orla tem um novo rival!',LA)],46),lin(752,512,[('Com o charmoso',LA),('Barba-Rubra',VE)],50),lin(955,588,[('e seu',LA),('lenço vermelho',VE),('ao vento!',LA)],50)); BR=(255,255,255)
    print(lin(246,1062,[('Quem ficará com as moedas',BR)],50),lin(262,1152,[('de ouro da Rocha da Caveira?!',BR)],50))
    for m,c in M_: cola(a,nd.gaussian_filter(borda(m,11),.5),P_)
    for m,c in M_: cola(a,m,c)
    T(a,poe(sh,'Aquário Vento em Popa',W/'lucon.ttf',1505,1925,1128,29,alin='c',traco=.02,cis=0),(74,140,250),[(6,(6,8,20))]); salva_(n,a)
def faces(a,M,y0,y1,ex=17,k=9):
    """letra laranja facetada: contorno preto, degrade e bisel claro em cima e a esquerda"""
    b=M>.5; top=b&~nd.shift(b,(k,0),order=0); esq=b&~nd.shift(b,(1,k-1),order=0)&~top; Y=np.arange(a.shape[0])[:,None,None]; g=np.clip((Y-y0)/(y1-y0),0,1); mx=lambda p,q:np.array(p,float)*(1-g)+np.array(q,float)*g; C=np.broadcast_to(mx((165,77,0),(255,124,0)),a[...,:3].shape).copy(); T_=np.broadcast_to(mx((236,212,194),(255,233,184)),C.shape); E_=np.broadcast_to(mx((206,146,104),(255,200,92)),C.shape)
    wt=nd.gaussian_filter(top.astype(float),.6)[...,None]; we=nd.gaussian_filter(esq.astype(float),.6)[...,None]; C=C*(1-we)+E_*we; C=C*(1-wt)+T_*wt; cola(a,borda(M,ex),(0,0,0)) if ex else 0; m=M[...,None]; a[...,:3]=a[...,:3]*(1-m)+C*m; return a
def poliaa(sh,p,k=4):
    im=Image.new('L',(sh[1]*k,sh[0]*k)); ImageDraw.Draw(im).polygon([(x*k,y*k) for x,y in p],fill=255); return np.array(im.resize((sh[1],sh[0]),Image.BOX))/255.
def nove():
    n='event1_22_0'; a=en(n); sh=a.shape; o=a.copy(); f=lambda v:(v[...,0]>140)&(v[...,2]<48)&(v[...,0]-v[...,1]>55)&(v[...,1]>52)&(v[...,1]<200); IM=W/'impact.ttf'
    # bloco esquerdo: fundo recuperado
    a,_=fundo(n,pol(a,(130,400,1130,900)),f,24,a,langs=['en','fr','ja0','ko','zhcn'])
    I=poliaa(sh,[(515,451),(652,474),(590,491),(383,834),(186,829),(262,806)]); N=emquad(sh,'NCRÍVEL',IM,[(592,562),(1080,684),(1074,862),(420,838)],esp=.03); O=emquad(sh,'O',IM,[(668,478),(742,496),(728,572),(652,552)]); 
    g_(a,(100,380,1960,960)); M=np.maximum(np.maximum(I,N),O); cola(a,borda(M,17),(0,0,0)); faces(a,np.maximum(I,N),700,745,0); faces(a,O,900,950,0,1)
    # bloco direito: a chapa preta original continua; troca NIN e TAIL
    z=pol(a,[(1215,600),(1470,525),(1480,540),(1521,712),(1523,722),(1640,690),(1652,700),(1720,820),(1722,905),(1330,905),(1325,800),(1215,780)]); lt=(o[...,0]>120)&(o[...,2]<215)&(o[...,0]>o[...,2]+20)|(lum(o)>150); pr=lum(o)<26
    # letras velhas = tudo dentro da chapa que nao e preto
    ch=poliaa(sh,[(1210,612),(1255,597),(1470,520),(1480,540),(1522,708),(1655,694),(1712,815),(1722,890),(1722,903),(1375,903),(1366,815),(1335,810),(1325,770),(1225,784)])>.5; L_=pol(a,[(1224,618),(1262,600),(1282,612),(1326,588),(1476,530),(1518,708),(1625,712),(1698,818),(1714,892),(1378,896),(1378,802),(1342,800),(1338,766),(1232,772)]); a[L_,:3]=np.where((o[L_][:,:3]>=0),0,0)
    V=emquad(sh,'NOV',IM,[(1226,620),(1474,532),(1517,706),(1236,768)],esp=.05); C=emquad(sh,'CAUDA',IM,[(1252,797),(1622,711),(1706,892),(1262,892)],esp=.03); K=np.maximum(V,C); fora=np.ones(sh[:2]); fora[:,1476:]=np.where(np.arange(sh[0])[:,None]<706,0,1); cola(a,borda(K,17)*(~pol(a,[(1476,530),(1960,300),(1960,900),(1716,900),(1708,840),(1695,815),(1650,712),(1522,708)])),(0,0,0)); faces(a,V,716,756,0); faces(a,C,716,752,0); salva_(n,a)
def traje():
    n='event3_04_0'; a=en(n); sh=a.shape; o=a.copy(); lap=lambda v:(lum(v)<172)&(v[...,3]>200); R_=[[(585,245),(665,225),(722,245),(722,262),(690,268),(600,298)],[(945,208),(965,203),(1232,335),(1232,392),(1150,405),(930,305)],[(1120,110),(1150,110),(1385,235),(1385,260),(1340,265),(1120,170)],[(1262,280),(1300,280),(1382,335),(1382,360),(1262,335)],[(1415,150),(1925,110),(1930,290),(1765,285),(1765,235),(1710,222),(1420,192)],[(1035,470),(1278,450),(1278,480),(1320,520),(1320,565),(1045,592),(1035,580)],[(930,930),(975,930),(1155,1035),(1155,1145),(1120,1145),(905,1030)]]
    fd=[lambda v:lum(v)<196]
    for p in R_: r=pol(a,p); a,_=fundo(n,r,lambda v:(lum(v)<176)&(v[...,3]>200),5,a,tol=20)
    g_(a,(560,90,1920,1160)); H_=W/'segoepr.ttf'; H_=W/'Inkfree.ttf'; cz=(74,72,64); M=np.zeros(sh[:2])
    L=[('Broche',(598,288),(718,258),24),('Constelações',(948,232),(1210,338),32),('por toda parte',(940,282),(1185,382),32),('Figurino',(1128,150),(1232,203),31),('do Show',(1246,205),(1358,252),29),('Solto',(1268,315),(1366,355),32),('As constelações brilham',(1424,186),(1895,140),32),('através',(1730,212),(1898,192),32),('do tecido',(1758,272),(1912,250),32),('Brilho vindo',(1046,510),(1262,492),32),('de dentro',(1056,566),(1232,548),32),('Enfeitar com',(946,972),(1150,1056),33),('babados!',(925,1024),(1088,1096),33)]
    for t,O,X,h in L: M=np.maximum(M,linha(sh,t,H_,O,X,h,traco=.05))
    M=nd.gaussian_filter(M,.6); rng=np.random.RandomState(5); tx=nd.gaussian_filter(rng.rand(*M.shape),1.1); tx=(tx-tx.mean())/tx.std(); cola(a,np.clip(M*(.86+.1*tx),0,1),cz); salva_(n,a)
from PIL import ImageFont
if __name__=='__main__': {'1':hat,'2':show,'3':nove,'4':traje}[sys.argv[1]]()
