# AA5: guia de TV, carta, cartaz, diario, planta do palco, portao do aquario, jornal, quadrinho, digitais, folheto
from fundo7 import *
from poster5 import T,g_,deg
from PIL import ImageFont
import sys
N_=lambda n:nm(n)
def larg(t,f,cap,esp=0):
    F0=ImageFont.truetype(str(f),200); return (F0.getlength(t)+esp*200*len(t))*cap/-F0.getbbox('H',anchor='ls')[1]
def corre(sh,ps,O,sl,cap,perp,k=1.,esp=0,maxw=None):
    """trechos [(texto,fonte,traco)] em sequencia na mesma linha; sl=inclinacao dy/dx; k=condensacao"""
    e=np.array([1,sl])/np.hypot(1,sl); M=np.zeros(sh[:2]); W0=sum(larg(t,f,cap,esp)*k for t,f,_ in ps)+cap*.33*k*(len(ps)-1); q=min(1,maxw/W0) if maxw else 1; O=np.array(O,float)
    for t,f,tr in ps: w=larg(t,f,cap,esp)*k*q; M=np.maximum(M,linha(sh,t,f,O,O+e*w,cap,esp=esp,traco=tr,perp=perp)); O=O+e*(w+cap*.33*k*q)
    return M
def kern(L,ang):
    k=np.zeros((L,L),np.uint8); c=(L-1)/2; d=np.array([np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang))])*c; cv2.line(k,tuple(int(round(c-q)) for q in d),tuple(int(round(c+q)) for q in d),1,1); return k
def grade(o,esc_=1.):
    """linhas retas da tabela (ficam), separadas das letras (saem)"""
    v=o[...,0]>o[...,1]+35; e=((lum(o)<172)&~v)|(v&(lum(o)<112)); e=e.astype(np.uint8); g=np.zeros(e.shape,np.uint8); n=int(110*esc_)|1
    for A in (18.6,19.1,19.6,20.1,113,113.6,114.2,114.8,115.4,116): g|=cv2.morphologyEx(e,cv2.MORPH_OPEN,kern(n,A))
    return g>0
def guia():
    n='event1_07_0'; a=en(n); o=a.copy(); hh=a.shape[0]; OY=90; sh=(hh+260,a.shape[1]+40,4); XB=int(np.flatnonzero(np.median(lum(o),0)>150).max())+1; o[:,XB:,:3]=(207,212,206); f=lambda x,y,q=0:(x/.879,(y+q)/.879); al=o[...,3]>200; G=grade(o); v=o[...,0]>o[...,1]+35; cir=nd.binary_closing(v,iterations=2); esc_=((lum(o)<150)&~v)|(v&(lum(o)<104)); hor=np.zeros(o.shape[:2],bool)
    for p in ([f(300,92),f(338,18),f(550,88),f(518,178)],[f(985,350),f(1025,258),f(1230,332),f(1195,420)],[f(1690,60,545),f(1735,-25,545),f(1880,30,545),f(1880,130,545)]): hor|=poli(o.shape[:2]+(4,),p)
    lb,k=nd.label(esc_&~nd.binary_dilation(G),np.ones((3,3))); fr=nd.mean(hor,lb,range(1,k+1)); num=nd.binary_dilation(np.isin(lb,1+np.flatnonzero(np.array(fr)>.7)),iterations=2)
    t=nd.binary_dilation(esc_&~G&~num,iterations=5)&~nd.binary_dilation(G,iterations=1)&~num&al; t[:,XB:]=False; pap=np.median(o[al&~v&(lum(o)>195)][:,:3],0); vm=np.median(o[v&(lum(o)>120)][:,:3],0); fino=nd.binary_erosion(cir,iterations=1)
    a[t&~cir,:3]=pap; a[t&cir,:3]=vm; bd=t&nd.binary_dilation(cir)&~fino; a[...,:3][bd]=nd.gaussian_filter(a[...,:3],(.8,.8,0))[bd]; g_(a,(0,0,o.shape[1],hh)); np.save(CL/'guia_num.npy',num); np.save(CL/'guia_cir.npy',cir); BO,RE=W/'framd.ttf',W/'FRABK.TTF'; RE=W/'framd.ttf'; P_=(30,-62); M=np.zeros(sh[:2]); b=lambda s:(s,W/'FRADM.TTF',.0); r=lambda s:(s,W/'FRABK.TTF',.012)
    B_=[((1100,-152),[[b('Hora do Dominó - Episódio 2')],[b('"Em Dez Partes: Reação em')],[b('Cadeia"'),r('Com: Tapa Buracco')],[r('e Max Blocos')]],720),
     ((82,112),[[b('Casei com um Yokai!'),r('(Reprise)')],[r('Episódio 8: "Espera! Você é')],[r('mesmo humano?" Com Gengi')],[r('Vite e Espera Dião')]],690),
     ((857,376),[[b('Luta Livre de Tenma')],[b('"Lobo Uivante vs. Vampiro')],[b('Galã"'),r('Narração lance a')],[r('lance de Timóteo')],[r('Crepúsculo.')]],720),
     ((638,808),[[b('Te Achei, Yokai!')],[b('"O Yokai da Amazônia"'),r('Entre')],[r('na caça ao Tofu Taro, um yokai')],[r('rico em proteínas que, dizem,')],[r('combate o câncer e doenças')],[r('do coração.')]],730),
     ((-9,567),[[b('Maravilhas do Cérebro')],[r('"Será que só usamos uma')],[r('pequena parte dele?"')]],590),
     ((-60,1090),[[b('OVNIs: Verdade ou Farsa?'),r('"Os')],[],[r('As aventuras de um')]],900),
     ((1868,126),[[b('Sessão da Tarde')],[b('"Herlock Ossos e o')],[b('Petisco Perdido"')],[r('Descubra quem roubou')],[r('os petiscos favoritos')],[r('do Sr. Ossos.')]],None),
     ((1650,664),[[b('Jornal do Vale: Especial')],[b('"Aumentam os Protestos')],[r('contra a Fusão"')]],None),
     ((1444,1108),[[b('Curso do Entardecer "Filosofia')],[b('Francesa Moderna"')],[r('Parte 1: Use a')],[r('Dr. ')]],None)]
    for (x,y),L,mw in B_:
        for i,ps in enumerate(L):
            if ps: M=np.maximum(M,corre(sh,ps,(x-30*i,y+62*i+OY),.356,37,P_,.93,maxw=mw))
    np.save(CL/'guia_M.npy',M.astype(np.float32)); m=M[OY:OY+hh,:o.shape[1],None].copy(); m[:,XB:]=0; pr=np.where(cir[...,None],(148,14,32),(48,50,48)); a[...,:3]=a[...,:3]*(1-m*.97)+pr*m*.97; sal(n,a)
def guia_item():
    n='item1_14_0'; d=en(n); o=en('event1_07_0'); H=sift(o,d); k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); ds=(d.shape[1],d.shape[0]); w=lambda q:cv2.warpPerspective(cv2.GaussianBlur(q.astype(np.float32),(0,0),.42/k),H,ds); M=np.clip(cv2.warpPerspective(cv2.GaussianBlur(np.load(CL/'guia_M.npy'),(0,0),.42/k),H@np.array([[1,0,0],[0,1,-90.],[0,0,1]]),ds),0,1); num=w(np.load(CL/'guia_num.npy'))>.15; v=d[...,0]>d[...,1]+30; lz=nd.gaussian_filter(nd.maximum_filter(np.where(v,0,lum(d)),25),14); r=lum(d)/np.maximum(lz,1); G=grade(np.dstack([d[...,:3]*(207/np.maximum(lz,1))[...,None],d[...,3]]),k*1.15)
    e=((r<.8)&~v)|(v&(r<.52)); t=nd.binary_dilation(e&~G&~num,iterations=2)&~G&~num; cir=(w(np.load(CL/'guia_cir.npy'))>.45)|nd.binary_closing(v,iterations=1); preenche(d,t&~cir); cr=np.median((d[...,:3]/lz[...,None])[v&(lum(d)>90)],0); vz=nd.binary_dilation(t,iterations=1)&cir; d[...,:3][vz]=(cr*lz[...,None])[vz]; m=M[...,None]; pr=np.where(cir[...,None],np.array((.70,.07,.15)),np.array((.235,.245,.235)))*lz[...,None]; d[...,:3]=d[...,:3]*(1-m*.96)+pr*m*.96; salva(N_(n),d)
def carta():
    n='item4_47_0'; a=en(n); sh=a.shape; v=lambda x,y:(x/3.26+60,y/3.26+40); r=pol(a,[v(120,140),v(300,110),v(840,95),v(940,290),v(910,480),v(640,640),v(240,680),v(170,470)])|pol(a,[v(635,625),v(1012,565),v(1015,612),v(640,680)])|pol(a,[v(755,838),v(1060,780),v(1128,810),v(1135,1040),v(1040,1130),v(835,1160)]); a,_=fundo(n,r,lambda q:lum(q)<120,2,a,langs=['en','de','fr']); g_(a,(80,60,430,410)); ft=W/'segoesc.ttf'; M=np.zeros(sh[:2])
    L=[('Oi, Nico!',(135,186),(290,152)),('Soube que explodiu uma bomba no meio',(155,280),(822,155)),('de um julgamento e já pensei em você.',(162,326),(830,196)),('Você sempre adorou botar fogo em tudo!',(172,374),(872,238)),('Queria estar aí, mas o treino está bem',(190,470),(890,332)),('complicado. Espero que você tenha visto',(202,515),(912,374)),('os episódios do Samurai de Aço que te',(212,562),(900,424)),('mandei! Não tem nada melhor para',(222,610),(850,484)),('levantar o astral!',(233,657),(560,592)),('Até breve,',(652,660),(880,612)),('Com tanto trabalho,',(772,872),(1060,808)),('aposto que você largou',(782,912),(1108,838)),('a faxina, mas tudo bem.',(791,952),(1118,878)),('A Perolinha é ótima',(802,992),(1112,922)),('nessas coisas. Trate de',(813,1032),(1105,966)),('mostrar que você dá',(823,1070),(1112,1004)),('valor a ela, viu?',(833,1108),(1070,1054))]
    a_=a
    for t,O,X in L: M=np.maximum(M,linha(sh,t,ft,v(*O),v(*X),8.6 if O[1]<800 else 7.6,traco=.028,perp=(-.12,-1)))
    cola(a,M*.97,(18,14,22)); sal(n,a)
def cartaz():
    n='event0_05_0'; a=en(n); sh=a.shape; o=a.copy(); v=lambda x,y:(x/1.378+540,y/1.378+120); rin=[(515,760),(500,650),(520,575),(560,575),(650,624),(700,620),(757,570),(730,515),(728,470),(765,455),(822,512),(940,516),(980,465),(1040,436),(1095,480),(1095,550),(1060,590),(1100,760)]; ri=pol(a,[v(*p) for p in rin])
    r=pol(a,[v(*p) for p in ((85,40),(735,40),(1000,200),(1110,400),(1100,450),(1040,470),(700,760),(290,720),(205,560),(170,380))])&~ri; ver=lambda q:(q[...,0]>185)&(q[...,1]<165)&(q[...,0]>q[...,1]+75); a,_=fundo(n,r,ver,27,a,langs=['en','de','fr','zhcn','zhtw','ko']); Lz=a.copy(); g_(a,(560,120,1420,680))
    ft=W/'BRLNSB.TTF'; M=np.maximum(emquad(sh,'Chega de',ft,[v(100,72),v(728,40),v(806,252),v(184,352)],traco=.01),emquad(sh,'injustiça!',ft,[v(196,372),v(985,222),v(1078,412),v(296,676)],traco=.01)); b=borda(M,4); s=nd.gaussian_filter(nd.shift(b,(15,-3),order=1),3)*.6; a[...,:3]*=1-s[...,None]*(1-np.array((.18,.18,.14))); cola(a,nd.gaussian_filter(b,.6),(250,236,238)); x=np.arange(sh[1]); C=np.stack([np.interp(x,[v(q,0)[0] for q in (100,350,600,900)],c) for c in ((214,246,255,255),(44,58,82,140),(50,62,86,140))],-1)[None]; m=M[...,None]; a[...,:3]=a[...,:3]*(1-m)+C*m; k=nd.gaussian_filter(ri.astype(float),.7)[...,None]; a[...,:3]=a[...,:3]*(1-k)+o[...,:3]*k; sal(n,a)
def diario():
    n='event3_01_0'; a=en(n); sh=a.shape; v=lambda x,y:(x/1.0667+300,y/1.0667+180); r=pol(a,[v(*p) for p in ((95,165),(500,205),(690,275),(690,345),(570,480),(220,480),(120,330))])|pol(a,[v(*p) for p in ((200,560),(330,540),(770,570),(870,650),(872,725),(600,810),(330,860),(230,730))])|pol(a,[v(*p) for p in ((705,75),(840,60),(1240,60),(1300,185),(860,370),(765,330))])|pol(a,[v(*p) for p in ((835,450),(1010,380),(1360,430),(1380,570),(985,740),(860,610))])|pol(a,[v(*p) for p in ((955,850),(1140,755),(1510,725),(1515,800),(1050,980),(960,925))]); a,_=fundo(n,r,lambda q:lum(q)<118,4,a); g_(a,(380,220,1740,1120)); ft=W/'Inkfree.ttf'; M=np.zeros(sh[:2]); E=(-.22,-1); D_=(-.3,-1)
    for t,O,X,h,p in [('Dia 22',(118,252),(262,222),47,E),('Relatório de Rotina',(138,328),(505,260),50,E),('Falar com o',(208,388),(452,350),50,E),('Heitor Matto.',(230,465),(540,409),50,E),('Dia 23',(222,638),(370,608),47,E),('Falar com o Heitor sobre',(240,716),(742,632),50,E),('o relatório de ontem.',(318,774),(790,712),50,E),('*Importante',(338,846),(590,806),50,E),('Dia 24',(732,166),(868,110),46,D_),('9:00',(750,232),(836,196),44,D_),('Preparar a simulação',(776,310),(1262,112),46,D_),('Confirmação final',(856,350),(1270,190),46,D_),('13:00',(852,528),(956,484),46,D_),('Reunião com o',(874,604),(1180,482),46,D_),('Sr. Wright sobre o',(948,646),(1344,494),46,D_),('seminário de treinamento',(982,722),(1424,552),46,D_),('14:00',(980,914),(1092,866),46,D_),('Começa a simulação!',(1058,958),(1508,790),48,D_)]: M=np.maximum(M,linha(sh,t,ft,v(*O),v(*X),h/1.0667,traco=.018,perp=p))
    cola(a,nd.gaussian_filter(M,.4)*.93,(44,44,46)); sal(n,a)
def planta():
    n='event3_05_0'; a=en(n); sh=a.shape; v=lambda x,y:(x/1.404+760,y/1.404+80); u=lambda x,y:(x/2+400,(y-648)/2+900); pr=lambda q:(lum(q)<150)&(q[...,:3].max(-1)-q[...,:3].min(-1)<30)
    a,_=fundo(n,pol(a,[v(*p) for p in ((165,70),(1430,470),(1415,560),(1365,565),(160,150))]),pr,4,a,langs=None); a,_=fundo(n,pol(a,[u(*p) for p in ((70,730),(1330,1290),(1320,1345),(1290,1340),(70,790))]),pr,4,a); g_(a,(840,100,1800,520)); g_(a,(430,930,1090,1270)); ft=W/'CENTURY.TTF'
    M=linha(sh,'Planta do Palco do Festival Escolar',ft,v(172,137),v(1392,546),37,traco=.03,esp=.03,perp=(.42,-1)); M=np.maximum(M,linha(sh,'Realização: Comissão do Festival Escolar',ft,u(80,778),u(1320,1322),21,traco=.03,esp=.03,perp=(.42,-1))); cola(a,M,(10,10,12)); sal(n,a)
def aquario():
    n='event2_00_0'; a=en(n); sh=a.shape; o=a.copy(); q1=lambda q:((q[...,0]>150)&(q[...,0]>q[...,1]*1.25)&(q[...,2]<190))|((q[...,0]>120)&(q[...,2]>q[...,1]+25)&(q[...,0]>q[...,1]+15)); r=pol(a,[(655,455),(780,415),(980,392),(1110,384),(1240,392),(1330,408),(1400,430),(1412,470),(1412,545),(1290,520),(1284,560),(840,560),(836,515),(668,545)]); a,_=fundo(n,r,q1,11,a)
    v=lambda x,y:(x/2.818+880,(y-1165)/2.818+720); g_(a,(600,370,1450,900)); tp=[(660,455),(890,407),(1110,390),(1290,404),(1410,436)]; bs=[(672,530),(890,489),(1110,474),(1290,486),(1398,518)]; FR=W/'ARLRDBD.TTF'; M=np.zeros(sh[:2])
    for t,X in (('VENTO',(676,950)),('EM',(980,1090)),('POPA',(1122,1372))): M=np.maximum(M,faixa(sh,t,FR,X,tp,bs,esp=.02,traco=.055))
    A=faixa(sh,'AQUÁRIO',FR,(862,1262),[(850,492),(1060,484),(1275,504)],[(850,550),(1060,527),(1275,553)],esp=.04,traco=.04)
    def relevo(M,V,esc_,som):
        E=np.zeros(sh[:2])
        for i in range(1,7): E=np.maximum(E,nd.shift(M,(i,-i*.3),order=1))
        s=nd.gaussian_filter(nd.shift(E,(4,0),order=1),2.5)*.5; a[...,:3]*=1-s[...,None]*(1-np.array(som)); cola(a,E,esc_); deg(a,M,V); hi=np.clip(M-nd.shift(M,(2.2,0),order=1),0,1); cola(a,nd.gaussian_filter(hi,.5)*.45,(255,225,190))
    relevo(M,[(395,(255,196,66)),(420,(255,158,66)),(455,(255,98,82)),(530,(250,62,84))],(196,44,64),(.1,.35,.45)); relevo(A,[(485,(236,112,180)),(550,(186,92,206))],(140,60,150),(.1,.35,.45))
    # arco da porta
    ci=lambda q:(q[...,1]>q[...,0]+45)&(q[...,2]>150)&(q[...,1]>115); r=pol(a,[v(*p) for p in ((280,1470),(400,1390),(545,1362),(700,1360),(850,1410),(1010,1540),(985,1620),(925,1615),(890,1570),(700,1480),(520,1485),(312,1562))]); a,_=fundo(n,r,ci,3,a); pts=lambda L:[v(*p) for p in L]; cv=lambda L:sorted(pts(L))
    M=np.zeros(sh[:2]); tpa=cv(((285,1470),(400,1400),(530,1374),(640,1370),(780,1392),(900,1452),(1008,1545))); bsa=cv(((312,1550),(420,1492),(530,1463),(640,1456),(760,1478),(860,1530),(950,1616)))
    # letras em arco: cada letra girada pelo angulo do arco
    M=faixa(sh,'AHOY, MARUJO!',FR,(v(300,0)[0],v(985,0)[0]),tpa,bsa,esp=.03,traco=.02)
    cola(a,nd.gaussian_filter(nd.shift(M,(1.6,.6),order=1),.6)*.8,(42,120,170)); cola(a,M,(98,196,232)); hi=np.clip(M-nd.shift(M,(1.2,0),order=1),0,1); cola(a,hi*.4,(200,240,250))
    for reg,q1_,q2_ in ((((188,1505),(222,1505),(260,1690),(226,1700),(186,1715),(160,1705),(146,1590),(172,1580)),((214,1512),(248,1682),(226,1690),(190,1520)),((178,1586),(186,1700),(164,1706),(150,1592))),(((1080,1572),(1112,1570),(1145,1735),(1118,1745),(1090,1752),(1060,1752),(1044,1640),(1072,1630)),((1108,1578),(1138,1732),(1116,1738),(1084,1584)),((1074,1638),(1086,1744),(1064,1750),(1048,1644)))):
        rg=pol(a,[v(*p) for p in reg]); base_=nd.gaussian_filter(nd.minimum_filter(a[...,1],7),2); ti=nd.binary_dilation(rg&(a[...,1]>base_+16),iterations=1)&rg; cor=np.percentile(a[ti][:,:3],85,axis=0); preenche(a,ti); L=np.maximum(emquad(sh,'CAPITÃ',W/'comic.ttf',[v(*p) for p in q1_],traco=.03),emquad(sh,'ORLA',W/'comic.ttf',[v(*p) for p in q2_],traco=.03)); cola(a,L*.9,cor)
    oc=np.zeros(sh[:2])
    for p in (((262,1618),(400,1462),(412,1470),(278,1626)),((398,1448),(420,1436),(436,1450),(420,1466),(436,1500),(446,1600),(318,1600),(318,1552),(392,1480)),((908,1425),(900,1420),(860,1470),(800,1487),(690,1495),(640,1530),(700,1510),(830,1500),(872,1485))): oc=np.maximum(oc,poli(sh,pts(p)).astype(float))
    oc=nd.gaussian_filter(oc,.5)[...,None]; a[...,:3]=a[...,:3]*(1-oc)+o[...,:3]*oc; sal(n,a)
def jornal():
    n='item1_10_0'; d=en(n); o,c=en('event1_10_0'),ab('event1_10_0'); H=sift(o,d); z=cobre(d,o,c,H,oc_=False,folga=4); k=nd.gaussian_filter(pol(d,[(53,120),(330,20),(480,400),(170,450),(88,217)]).astype(float),.7)[...,None]; salva(N_(n),d*(1-k)+z*k)
def quadrinho():
    n='item3_08_0'; a=en(n); sh=a.shape; v=lambda x,y:((x-624)/6.2+80,y/6.2+210); r=pol(a,[v(*p) for p in ((690,120),(960,165),(1155,230),(1158,402),(1110,402),(770,320))]); a,_=fundo(n,r,lambda q:(lum(q)>165)&(q[...,2]>q[...,0]-4)|((q[...,2]>120)&(q[...,0]<45)&(q[...,1]<95)),2,a,langs=['en','de','fr']); g_(a,(80,225,175,285)); M=linha(sh,'Protesto!',W/'timesbd.ttf',v(620,302),v(1143,388),18.5,traco=.03,perp=(.1,-1)); cl_=pol(a,[v(*p) for p in ((668,60),(1200,60),(1200,480),(835,480))]); M*=nd.gaussian_filter(cl_.astype(float),.5); cola(a,nd.gaussian_filter(borda(M,1.5)*cl_,.4),(206,228,236)); cola(a,M,(18,58,150)); sal(n,a)
def digitais():
    n='item4_40_0'; a=en(n); sh=a.shape; pr=lambda q:lum(q)<205; a=limpo(n,pol(a,[(150,150),(512,58),(512,118),(162,206)]),pr,3,a=a); a=limpo(n,pol(a,[(262,432),(415,395),(425,445),(268,480)]),pr,3,a=a); g_(a,(140,40,512,490)); fT=W/'timesbd.ttf'
    M=corre(sh,[('DADOS DAS DIGITAIS',fT,.05)],(169,197),-.253,33,(-.27,-1),.9,esp=.01); M=np.maximum(M,corre(sh,[('DADOS 01',fT,.05)],(266,471),-.253,31,(-.27,-1),.88)); rng=np.random.RandomState(3); f=lambda s:nd.gaussian_filter(rng.rand(*sh[:2]),1.7)*s; dx,dy=f(1),f(1); dx=(dx-dx.mean())/dx.std()*.75; dy=(dy-dy.mean())/dy.std()*.75; y,x=np.indices(sh[:2]); M=nd.map_coordinates(M,[y+dy,x+dx],order=1)
    m=M[...,None]*(a[...,3:]>200); a[...,:3]=a[...,:3]*(1-m)+a[...,:3]*.455*m; sal(n,a)
def folheto():
    n='item4_14_0'; a=en(n); sh=a.shape; v=lambda x,y:((x-1248)/2.818+240,y/2.818); r=pol(a,[v(*p) for p in ((1335,60),(1390,55),(1745,185),(1745,262),(1690,262),(1335,140))]); q=nd.binary_dilation(r&((a[...,1]>125)|(a[...,0]>a[...,2]+5)),iterations=3)&r; preenche(a,q); g_(a,(262,12,425,100)); M=linha(sh,'Centro Espacial',W/'ARLRDBD.TTF',v(1338,126),v(1728,254),14.5,traco=.02,perp=(.31,-1)); cola(a,nd.gaussian_filter(borda(M,2.6),.5),(246,164,44)); cola(a,M,(255,252,240)); sal(n,a)
D={'1':guia,'2':carta,'3':cartaz,'4':diario,'5':planta,'6':aquario,'7':jornal,'8':quadrinho,'9':digitais,'a':folheto,'b':guia_item}
if __name__=='__main__': D[sys.argv[1]]()
