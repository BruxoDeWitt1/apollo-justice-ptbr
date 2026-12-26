# AA4: turne dos Gavinners, bastidores, estadio
from liso import *; import sys
TR=W/'trebucbd.ttf'; CA=W/'CANDARAB.TTF'; SE=Path('../fontes/fot-seuratpron-m.otf'); TB=W/'timesbd.ttf'; KR=W/'ITCKRIST.TTF'; FO=W/'FORTE.TTF'; TT='TURNÊ CULPADO DA ACUSAÇÃO'; VE='VERÃO 20XX'
def estadio():
    n='bg0027'; a=en(n); sh=a.shape; escuro(a,n,(1520,700,1815,750),vert=3)
    liso(a,[(290,186),(336,163),(339,192),(293,207)],lambda v:v[...,1]>nd.median_filter(v[...,1],31)+7,3); liso(a,[(388,147),(482,132),(482,168),(388,180)],lambda v:v[...,1]>nd.median_filter(v[...,1],41)+7,3)
    cl=lambda v:lum(v)<236
    v_=[([(80,851.5),(189,863.5),(298,864.5)],[(80,827.5),(189,841),(298,843.5)],(79,300),(86,176,140)),([(214,758),(305,779),(408,791)],[(214,736),(305,757),(408,771)],(214,409),(238,166,118))]
    for d,e,Y,c in v_: liso(a,[(e[0][1]-3,Y[0]-3),(d[0][1]+4,Y[0]-3),(d[1][1]+3,d[1][0]),(d[2][1]+2,Y[1]+2),(e[2][1]-3,Y[1]+2),(e[1][1]-4,e[1][0])],cl,2)
    guarda(a)
    cola(a,linha(sh,TT,CA,(1531,732),(1809,731),20.5),(208,202,198)); cola(a,linha(sh,VE,TR,(1624,748.5),(1706,748.5),9),(178,168,158))
    cola(a,linha(sh,'TURNÊ',SE,(294,202),(336,188),13,traco=.01),(196,168,208)); cola(a,linha(sh,'AO VIVO',SE,(390,172.5),(477,163),18.5,traco=.02),(206,182,216))
    for d,e,Y,c in v_:
        ex=[(y,x+(x-x2)*.02) for (y,x),(_,x2) in zip(d,e)]; cola(a,desce(sh,'CULPADO DA ACUSAÇÃO',TB,Y,[(y,x-.5) for y,x in d],[(y,x-2.5) for y,x in e]),c)
    sal(n,a)
def corredor(n):
    a=en(n); sh=a.shape; escuro(a,n,(420,604,640,692),['de','en','fr','zhcn','zhtw'],vert=3)
    liso(a,[(1573,189),(1674,106),(1674,151),(1574,227)],esc(203),2); p1=[(1361,362),(1397,336),(1398,362),(1362,386)]; liso(a,[(1360.5,375),(1402.5,340),(1402.5,369.5),(1360.5,403)],esc(222),2)
    vis=pintura(a,[(416,1062),(550,1056),(552,1106),(418,1110)],(232,140,20),(160,188,200),60,.12,3,2,forca=False); guarda(a)
    g=pol(a,[(400,590),(601,590),(613,620),(617,647),(618,674),(613,700),(400,700)]).astype(float)
    cola(a,emquad(sh,TT,CA,[(425,600),(662,616),(662,660),(425,664)])*g,(214,204,206)); cola(a,emquad(sh,VE,TR,[(516,664),(582,665),(582,683),(516,684)])*g,(196,176,170))
    cola(a,emquad(sh,'Camarim nº 2',SE,[(1576,189),(1672,112),(1672,144),(1577,218)],traco=.012),(84,84,112)); cola(a,emquad(sh,'Camarim nº 1',SE,[(1362,380),(1400,346),(1400,362),(1362,396)],traco=.01),(110,110,132))
    cola(a,emquad(sh,'CULPADO',TB,[(423,1073),(541,1067),(539,1098),(426,1103)])*mista([vis]),(164,192,204)); sal(n,a)
def esc(l): return lambda v:lum(v)<l
def camarim():
    n='bg0024'; a=en(n); sh=a.shape; escuro(a,n,[(1135,400),(1330,345),(1440,325),(1445,370),(1340,412),(1140,440)],['de','en','fr','zhcn','zhtw'],vert=3)
    o=en(n); maioria(a,n,(1625,476,1690,536)); maioria(a,n,(1690,492,1772,520)); escuro(a,n,(1575,345,1812,412)); escuro(a,n,(1558,468,1632,530)); escuro(a,n,(1766,492,1808,522))
    liso(a,[(3543,490),(3714,501.5),(3714,529.5),(3543,519)],lambda v:v[...,1]>86,3); guarda(a)
    fio=nd.binary_dilation((o[...,2].astype(float)-o[...,0]>52)&(o[...,1].astype(float)<230),iterations=1); f=1-nd.gaussian_filter(fio.astype(float),.6)
    cola(a,linha(sh,TT,CA,(1144,428.5),(1434,356),18.5)*f,(238,226,232)); cola(a,linha(sh,VE,TR,(1246,420.5),(1332,400.5),8.5)*f,(228,206,206))
    f2=1-nd.gaussian_filter(nd.binary_dilation((o[...,2].astype(float)-o[...,0]>75),iterations=1).astype(float),.6)
    cola(a,linha(sh,'CASO ENCERRADO',TB,(1584,374),(1799,396),21)*f2,(238,142,164))
    for t,O,X,c in (('Neste verão...',(1574,486),(1650,491),(176,204,214)),('Uma produção Águias da Lei',(1573,504),(1770,517),(176,204,214)),('“Caso Encerrado”',(1573,521.5),(1690,529.5),(232,130,146))): cola(a,linha(sh,t,W/'times.ttf',O,X,10.5)*.92,c)
    cola(a,emquad(sh,'NÃO ABRIR',CA,[(3556,498),(3702,509),(3702,527.5),(3556,516.5)],traco=.004),(246,226,220)); sal(n,a); d=np.abs(a[...,:3].astype(float)-o[...,:3]).max(-1)>0
    for m in ('bg0023','bg0033'): b=en(m); b[d]=a[d]; sal(m,b)
def sala():
    n='bg0031'; a=en(n); sh=a.shape; liso(a,[(1462,396),(1524,408),(1508,425),(1472,420)],lambda v:v[...,1]<228,3)
    liso(a,[(1800,1066),(1812,1050),(1824,1042),(1891,1117),(1906,1141),(1904,1178),(1896,1188),(1884,1187),(1850,1158),(1800,1092)],esc(150),3,2); guarda(a)
    cola(a,linha(sh,'PATRULHA',W/'arialbd.ttf',(1801,1079),(1893,1187),25),(56,56,58)); sal(n,a)
def magica():
    n='bg0028'; a=en(n); sh=a.shape; o=en(n)
    cl=lambda v:v[...,0]<225
    liso(a,[(667,329),(692,321),(765,514),(740,521)],lambda v:v[...,0]<212,2); liso(a,[(824,219),(854,218),(891,426),(859,425)],lambda v:(v[...,2]<232)|(v[...,1]<222),2)
    es=(o[...,0]>235)&(o[...,2]<150); es=nd.binary_dilation(nd.binary_opening(es,iterations=3),iterations=2)&(np.indices(sh[:2])[0]<150); q=pol(a,[(846,60),(868,58),(908,262),(882,270)]); liso(a,[(842,55),(872,56),(899,158),(909,269),(876,267),(863,160)],lambda v:v[...,0]<205,2); a[es]=o[es]
    P_=caixa(sh,(1622,583,1812,750)); v=o[...,:3].astype(float); L=(v[...,1]>75)|(v[...,2]<120); kan=pol(a,[(1500,560),(1622,560),(1634,640),(1640,700),(1630,770),(1500,770)]); tam=pol(a,[(1746,739),(1640,772),(1800,772)])
    T=nd.binary_dilation(L&P_,iterations=3)&P_&~tam; normal(a,P_&~T&~tam,T,8); guarda(a)
    k=lambda M,c: cola(a,M,c)
    k(linha(sh,'Trupe Gramarye',KR,(675,338),(735,511),14),(96,206,176)); k(linha(sh,'Show de Mágica',KR,(833,230),(866,415),15),(246,178,132)); k(linha(sh,'Trupe Gramarye',KR,(850,68),(885,262),17)*(1-es),(98,212,172))
    M=np.maximum.reduce([faixa(sh,'Show de',FO,(1634,1778),[(1634,604),(1705,592),(1778,590)],[(1634,652),(1705,640),(1778,638)]),faixa(sh,'Mágica',FO,(1626,1804),[(1626,658),(1715,648),(1804,646)],[(1626,736),(1715,726),(1804,724)])]); tol=1-nd.gaussian_filter(tam.astype(float),.6)
    G=np.clip(nd.gaussian_filter(nd.binary_dilation(M>.4,iterations=4).astype(float),2.2)*1.0,0,1); k(G*.9*tol,(255,246,238)); y=np.indices(sh[:2])[0]; r=np.clip(np.where(y<650,(y-590)/60.,(y-655)/75.),0,1)[...,None]; cor=np.array([250,78,20.])*(1-r)+np.array([255,216,20.])*r
    m=(M*tol)[...,None]; a[...,:3]=(a[...,:3]*(1-m)+cor*m).round().astype(a.dtype); sal(n,a)
if __name__=='__main__':
    x=sys.argv[1]; corredor(x) if x.startswith('bg') else globals()[x]()
