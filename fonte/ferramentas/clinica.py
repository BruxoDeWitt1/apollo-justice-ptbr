from barraca2 import *
from scipy.spatial import cKDTree
from scipy.interpolate import splprep,splev
MAO=W/'segoepr.ttf'; SEU=F/'fot-seuratpron-m.otf'; SER=F/'fot-telopminpron-h.otf'
def curva(sh,t,fonte,pts,alt,esp=0,traco=0,folga=1.):
    m,x0,b,cap,w=texto(t,fonte,esp,traco); tck,_=splprep(np.array(pts,float).T,s=0,k=3); c=np.array(splev(np.linspace(-.12,1.12,3000),tck)).T
    u=np.linspace(-.12,1.12,3000); ds=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; ds-=np.interp(0,u,ds); L=np.interp(1,u,ds)*folga; T=cKDTree(c); tg=np.gradient(c,axis=0); tg/=np.hypot(*tg.T)[:,None]
    def fn(X,Y):
        d,i=T.query(np.c_[X.ravel(),Y.ravel()]); e=np.c_[X.ravel(),Y.ravel()]-c[i]; q=(e[:,0]*tg[i,1]-e[:,1]*tg[i,0]); return (ds[i]*w/L+x0).reshape(X.shape),(b-q*cap/alt).reshape(X.shape)
    return deforma(m,fn,sh)
if __name__=='__main__':
    # fachada
    n=G+'02_dtcbg__bg000f_iml3.en'; a=abre(n); J=abre(n[:-3]); sh=a.shape; o=limpa(a,caixa(sh,(1385,172,1770,321)),lambda z:(z[...,0]>62)&(z[...,0]-z[...,2]>22),None,3)
    al=np.maximum(linha(sh,'Clínica',SER,(1439,247),(1727,247),60,larg=288),linha(sh,'Médici',SER,(1444,317),(1722,317),60,larg=278))
    Y,X=np.mgrid[0:sh[0],0:sh[1]]; z=np.clip(np.sin((X+Y*.9)/26)*4+np.sin((X+Y*.9)/61)*3+.6,0,1)[...,None]; cor=np.array([147,126,42])*(1-z)+np.array([190,164,48])*z; cola(o,al,cor)
    R=poli(sh,[(1258,737),(1404,735),(1407,760),(1262,764)]); o=limpa(o,R,lambda z:lum(z)<128,None,2); cola(o,nd.gaussian_filter(linha(sh,'Clínica Médici',SER,(1265,757),(1400,754),12),.5)*.85,(58,66,72))
    # placa
    q=xf(2450,130,1.4,1870); R=poli(sh,q((190,1955),(900,1985),(900,2250),(190,2205)))
    o=limpa(o,R,lambda z:(z[...,0]-z[...,2]>52)|((z[...,0]-z[...,2]>38)&(lum(z)<140)),None,4)
    def tr(*ls):
        m=Image.new('L',(sh[1],sh[0])); d=ImageDraw.Draw(m)
        for p in ls:
            p=q(*p); d.line(p,fill=255,width=32,joint='curve')
            for x,y in p: d.ellipse([x-15.5,y-15.5,x+15.5,y+15.5],fill=255)
        return np.array(m)/255.
    al=tr(((262,1985),(232,2160),(410,2178)),((662,2058),(562,2205)),((662,2058),(800,2222)),((616,2148),(738,2156)),((668,2002),(738,1992)))
    rs=np.random.RandomState(4); N=nd.gaussian_filter(rs.rand(sh[0],sh[1]),(16,5)); s=N[200:400,2600:3050]; z=np.clip((N-s.mean())/s.std()*.28+.25,0,.75)[...,None]
    al=nd.gaussian_filter(al,1.1)*poli(sh,q((118,1915),(1005,1990),(960,2285),(75,2205))); cola(o,al,np.array([128,74,33])*(1-z)+np.array([160,128,96])*z); salva(n,o)
    mostra(n,(1200,150,1800,780),1,'r1'); mostra(n,(2450,130,3250,450),1.3,'r2')
    miniatura(G+'08_thumbnail__destination__thumb06_iml3.en',n,.6,-1252,0,(-40,0,40)); mostra(G+'08_thumbnail__destination__thumb06_iml3.en',(0,0,1024,768),.8,'r3')
    miniatura('gui__launcher__2_museum__21_gallery__tex__artview__bg000f_thumb_iml3.en',n,.2217,0,0)
    # prontuario
    esc=lambda z:lum(z)<150
    def pront(n,regs,ls,d,v,out):
        a=abre(n); sh=a.shape; R=np.zeros(sh[:2],bool)
        for r in regs: R|=poli(sh,r)
        o=limpa(a,R,lambda z:lum(z)<205,None,d)
        for t,O,X,alt,w in ls: cola(o,linha(sh,t,MAO,O,X,alt,traco=.008,larg=w),(58,61,63))
        salva(n,o); mostra(n,*v,out)
    q=xf(150,450,1)
    pront(G+'04_cutscene__eventcut__bg_evt21_iml3.en',[q((70,160),(600,150),(600,290),(70,290)),q((775,36),(1180,36),(1180,124),(775,122)),q((775,222),(1180,225),(1180,306),(775,306))],
      [('Lóki Kitaki',(242,701),(660,693),72,418),('Errasmo Médici',(942,560),(1368,562),54,425),('Alita Noivaes',(942,743),(1290,745),54,352)],3,((150,450,1430,780),1),'r4')
    q=xf(80,130,4,333)
    pront(G+'08_thumbnail__evidence__it0059_iml3.en',[q((60,530),(560,530),(560,650),(60,650)),q((655,445),(1040,445),(1040,515),(655,515)),q((655,595),(1040,595),(1040,665),(655,665))],
      [('Lóki Kitaki',(101,201),(200,201),16.5,103),('Errasmo Médici',(247,173),(340,173),12.3,96),('Alita Noivaes',(247,211),(330,211),12.3,80)],1,((80,130,360,230),4),'r5')
    # chinelo
    n=A+'itm0009__textures__gs4_surippa_iml4.en'; a=abre(n); sh=a.shape; lz=lambda z:(z[...,0]>95)&(z[...,2]>155); o=limpa(a,caixa(sh,(10,375,440,490)),lambda z:z[...,0]>85,abre(n[:-3]),3)
    xs=np.linspace(50,405,9); cola(o,curva(sh,'Clínica Médici',SEU,[(x,445+((x-235)/185)**2*31) for x in xs],60,traco=.018),(255,255,255)); salva(n,o); mostra(n,(0,256,512,600),1.5,'r6')
    n=G+'08_thumbnail__evidence__it0017_iml3.en'; a=abre(n); J=abre(n[:-3]); sh=a.shape; R=poli(sh,[(108,308),(104,250),(120,212),(145,186),(170,172),(200,176),(202,200),(170,230),(148,262),(146,305)])|poli(sh,[(194,194),(191,150),(222,104),(240,93),(272,97),(272,104),(244,130),(226,160),(226,194)])
    o=limpa(a,R,lambda z:(z[...,0]>78)&(z[...,2]>100),None,2)
    al=np.maximum(curva(sh,'Clínica Médici',SEU,[(141,302),(141,275),(145,250),(158,224),(178,203),(201,186)],23,traco=.02),curva(sh,'Clínica Médici',SEU,[(222,191),(221,168),(224,150),(236,130),(253,112),(275,97)],19,traco=.02))
    al*=(o[...,1]-o[...,0]>60); cola(o,nd.gaussian_filter(al,.35),(255,255,255)); salva(n,o); mostra(n,(100,80,290,320),3,'r7')
