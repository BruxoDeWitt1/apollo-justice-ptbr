# AA4: clinica (bg0006), portao do parque (bg000b/c), hospital (bg0014), garagem (bg0008/1e/15/16/21/22)
from liso import *; import sys
TB=W/'timesbd.ttf'; AR=W/'arial.ttf'; RD=W/'ARLRDBD.TTF'; SE=Path('../fontes/fot-seuratpron-m.otf'); AN=W/'ARIALNB.TTF'
def esc_(lim): return lambda v:lum(v)<lim
def apagar(a,n,reg,tinta,dil=3,langs=None): r=pol(a,reg) if not isinstance(reg,tuple) else caixa(a.shape,reg); r_,_=fundo(n,r,tinta,dil,a,langs) ; a[...]=r_
def clinica():
    n='bg0006'; a=en(n); sh=a.shape; cz=(70,70,72)
    apagar(a,n,(282,3,456,36),esc_(120),3); liso(a,(751,205,965,248),esc_(205),3); liso(a,(1018,287,1173,312),lambda v:(v[...,0]-v[...,1]>14),3)
    liso(a,[(580,288),(692,288),(692,358),(640,358),(606,364),(580,364)],esc_(170),4,4); liso(a,(1003,357,1062,396),lambda v:lum(v)<nd.maximum_filter(lum(v),9)-9,2)
    rv=[((1069,438,1175,451),1072,454),((1075,462,1182,474.),1078,478),((1084,487,1190,501),1086,502),((1087,515,1199,534),1091,531)]
    for z,x,b in rv: liso(a,tuple(int(q) for q in z),esc_(172),2,2)
    a[519:537,988:1036,:3]=np.median(a[508:513,995:1030,:3],(0,1)); guarda(a)
    cola(a,emquad(sh,'EXAMES',TB,[(303,9),(433,9),(433,31),(303,31)]),cz); cola(a,emquad(sh,'RECEPÇÃO',TB,[(757,212),(958,212),(958,242),(757,242)]),cz)
    cola(a,emquad(sh,'Silêncio',TB,[(1042,290),(1150,290),(1150,309),(1042,309)]),(196,108,104))
    cola(a,np.maximum(linha(sh,'Faça sua',AR,(585,323),(690,323),27),linha(sh,'doação',AR,(585,355),(674,355),27)),(76,78,84))
    cola(a,np.maximum(linha(sh,'Aparelhos',W/'times.ttf',(1003,373),(1056,373),9),linha(sh,'médicos',W/'times.ttf',(1008,389),(1050,389),9))*.8,(140,152,158))
    for z,x,b in rv: cola(a,linha(sh,'Saúde Hoje',W/'comicbd.ttf',(x,b),(x+99,b),14)*caixa(sh,tuple(int(q) for q in z)),(120,80,90))
    cola(a,linha(sh,'Saúde Hoje',W/'comicbd.ttf',(989,534),(1031,534),9)*caixa(sh,(985,515,1036,537)),(74,58,128)); sal(n,a)
def parque(n):
    a=en(n); sh=a.shape; vd=lambda v:((v[...,1]>v[...,0]+25)&(v[...,1]>v[...,2]+18))|((lum(v)<175)&(v[...,0]<v[...,1]+8))
    r=[(2925,214),(3060,190),(3300,150),(3500,98),(3706,68),(3716,205),(3300,286),(2935,347)]; q=pol(a,r); apagar(a,n,r,vd,4); guarda(a)
    M=faixa(sh,'Parque do Povo',RD,(2944,3676),[(2944,213),(3300,160),(3676,92)],[(2944,308),(3300,262),(3676,192)],traco=.012)
    S_=np.zeros_like(M); S_[8:,5:]=M[:-8,:-5]; cola(a,S_*.95,(110,142,122)); cola(a,M,(98,218,112)); sal(n,a)
def hospital():
    n='bg0014'; a=en(n); sh=a.shape
    apagar(a,n,(1200,218,1404,276),esc_(200),3); [liso(a,q,lambda v:np.abs(lum(v)-nd.gaussian_filter(nd.median_filter(lum(v),75),4))>4.5,4,7) for q in ([(1550,226),(1742,146),(1756,214),(1562,290)],[(1780,92),(2026,3),(2042,90),(1788,192)])]
    apagar(a,n,(885,444,926,458),lambda v:lum(v)<188,2); liso(a,[(1680,826),(1688,822),(1783,858),(1775,891),(1677,856)],esc_(212),2,3)
    liso(a,[(1538,424),(1611,401),(1611,434),(1573,446),(1573,459),(1538,461)],lambda v:(v[...,2]-v[...,0]>17),2); liso(a,(1542,567,1576,580),lambda v:v[...,0]>172,2); guarda(a)
    cola(a,emquad(sh,'Recepção',SE,[(1210,229),(1395,229),(1395,259),(1210,259)],traco=.012),(104,106,128))
    for t,Q in (('Visitantes',[(1555,227),(1744,151),(1750,197),(1566,275)]),('Pacientes',[(1788,112),(2022,25),(2026,87),(1797,172)])):
        M=emquad(sh,t,SE,Q,traco=.014); D=np.zeros_like(M); D[5:,3:]=M[:-5,:-3]; cola(a,D*.8,(70,84,122)); cola(a,M,(226,232,244))
    cola(a,emquad(sh,'RAIO-X',AR,[(888,447),(923,447),(923,454.7),(888,454.7)]),(120,128,150)); cola(a,emquad(sh,'Recepção',SE,[(1686,828),(1777,861),(1773,881),(1681,848)],traco=.01),(104,106,128))
    B=nd.gaussian_filter(np.maximum(linha(sh,'Seu plano de saúde',W/'arialbd.ttf',(1539.5,438),(1608,420),7),linha(sh,'vai mudar',W/'arialbd.ttf',(1539.5,457),(1571,450),7)),.7); cola(a,B,(112,158,200)); cola(a,linha(sh,'Confira!',W/'arialbd.ttf',(1545,577.5),(1573,576.5),6.2),(232,255,244)); sal(n,a)
def acha_t(n):
    """escala e deslocamento de bg0008 -> n (mesma pilha de caixas, camera mais perto)"""
    if n=='bg0008': return 1,0,0
    o=lum(en('bg0008')).astype(np.float32); d=lum(en(n)).astype(np.float32); m=None
    for s in ([1.] if '1e' in n else np.arange(1.3,1.44,.004)):
        c=(480,60,720,700) if s==1 else (612,370,720,560); t=o[c[1]:c[3],c[0]:c[2]]; t=cv2.resize(t,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR); r=cv2.matchTemplate(d[:900,:900],t,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(r)
        if m is None or v>m[0]: m=(v,s,p[0]-c[0]*s,p[1]-c[1]*s)
    print(n,m); return m[1:]
def garagem(n):
    a=en(n); sh=a.shape; s,dx,dy=acha_t(n); p=lambda *P:[(x*s+dx,y*s+dy) for x,y in P]; L=[]
    E_=lambda t,f,Q,**kw:emquad(sh,t,f,p(*Q),**kw); LN=lambda t,f,O,X,c,**kw:linha(sh,t,f,p(O)[0],p(X)[0],c*s,**kw)
    def item(polis,sup,tin,M,tol=22,ini=.12,dl=2,forca=False): L.append((M*mista([pintura(a,p(*q),sup,tin,tol,ini,3*s,dl,forca and i>0) for i,q in enumerate(polis)]),tin))
    if s==1:
        item([[(527,268),(548,255),(553,302),(527,302)],[(579,197),(612,187),(634,187),(588,258),(585,258)]],(82,89,93),(96,30,17),LN('FRÁGIL',TB,(563,302),(626,201),26))
        item([[(212,1014),(233,1014),(233,1058),(212,1058)],[(277,1014),(316,1014),(316,1058),(277,1058)],[(355,1014),(449,1014),(449,1058),(355,1058)]],(74,74,63),(35,35,30),E_('CORPO HUMANO',AN,[(214,1019),(445,1019),(445,1054),(214,1054)],esp=.06))
        item([[(284,1092),(317,1102),(314,1142),(284,1130)],[(352,1112),(446,1160),(436,1194),(420,1190),(352,1152)]],(109,111,104),(116,54,32),LN('FRÁGIL',TB,(289,1127),(431,1185),25.5))
        item([[(410,613),(446,613),(444,633),(420,637)],[(484,613),(525,613),(525,640),(491,640)]],(54,69,81),(28,44,57),LN('4 Saúde',W/'times.ttf',(413,635),(512,635),19),16)
    item([[(550,360),(560,360),(566,398),(552,398)],[(594,355),(691.5,355),(691.5,388),(660,394),(599,400)]],(90,99,106),(114,18,18),E_('PARA CIMA',TB,[(552,378),(689,369),(689,385.5),(552,395)]),26)
    item([[(494,503),(511,503),(519,536),(492,536)],[(556,503),(579,503),(582,532),(560,532)],[(615,503),(690,503),(690,538),(619,538)]],(68,80,79),(12,46,64),E_('Medicamentos',TB,[(499,510),(688,511),(688,534),(499,532)],traco=.01),20)
    item([[(498,703),(536,703),(545,742),(481,742)],[(588,698),(605,698),(611,735),(592,735)]],(80,114,98),(33,62,60),E_('TAPA-OLHOS',W/'times.ttf',[(478,714),(607,714),(607,737),(478,737)],traco=.01),30,dl=3,forca=True)
    guarda(a)
    for M,c in L: cola(a,M,c)
    sal(n,a)
if __name__=='__main__':
    x=sys.argv[1]; {'c':clinica,'h':hospital}[x]() if x in 'ch' else parque(x+'') if x in('bg000b','bg000c') else garagem(x+'')
