# AA6: rotulos das plantas. H=rotulo com halo claro; R=rotulo simples; T=rotulo solto (sprite transparente)
from rotulos5 import *
from reveste6 import troca
def halo(a,b,ls,cap,claro=False,thr=.6,ap=11,maxw=None,c=None,corh=(226,221,216),r=8,entre=1.45,fonte=SEU5,cort=None,alin='c'):
    x0,y0,x1,y1=b; sh=a.shape; reg=caixa(sh,b); L=lum(a); m=reg&(a[...,3]>128); t=m&(L<150)&(np.ptp(a[...,:3],axis=2)<60); q=a[t][:,:3]; cor=np.array(cort if cort is not None else np.median(q[lum(q[None])[0]<=np.percentile(lum(q[None])[0],50)],0))
    # halo+tinta: area bem clara ligada a letra
    h=reg&(L>205); m=nd.binary_dilation(h&caixa(sh,(x0+3,y0+3,x1-3,y1-3)),iterations=5)&reg; m=nd.binary_fill_holes(nd.binary_closing(m,iterations=6))&reg
    if ap is not None: J=(slice(y0-20,y1+20),slice(x0-20,x1+20)); p=a[J].copy(); a[J]=preenche(p,m[J])
    al=desenha(sh,ls,c or ((x0+x1)/2,(y0+y1)/2),cap,maxw or (x1-x0)*1.05,fonte=fonte,entre=entre,alin=alin); d=nd.distance_transform_edt(al<.5); o=np.clip(r+1-d,0,1)*np.clip((r+3-d)/3,0,1); cola(a,o,corh); cola(a,al,cor); return a
def carrega(n): return abre(nome(n))
def sg(n,a): salva(nome(n),a)
def mesa(a):
    m=caixa(a.shape,(745,470,1160,552)); L=lum(a); lb,_=nd.label((L>205)&m); preenche(a,nd.binary_dilation(m&((L>205)|(L<120)),iterations=5)&caixa(a.shape,(740,466,1165,556)))
    im=Image.new('L',(a.shape[1],a.shape[0])); d=ImageDraw.Draw(im); d.rectangle((799,474,1087,547),fill=255); cola(a,np.array(im)/255.,(48,38,32)); d.rectangle((0,0,*im.size),fill=0); d.rectangle((806,481,1080,540),fill=255); cola(a,np.array(im)/255.,(228,227,224)); al=desenha(a.shape,['Mesa dos Noivos'],(943,511),38,420); di=nd.distance_transform_edt(al<.5); cola(a,np.clip(9-di,0,1)*np.clip((11-di)/3,0,1),(228,227,224)); cola(a,al,(70,58,50))
def tudo():
    S='Sala do','Tesouro'
    a=R('event0_16_0',[((840,205,1140,335),list(S),{'cap':42,'thr':.8,'d':6}),((1235,740,1470,870),['Grande','Escadaria'],{'cap':33,'w':235,'c':(1385,806),'thr':.8,'d':6,'tudo':1})],grava=False); a=carrega('event0_16_0') if 0 else a; q=(94,78,66); cola(a,poli(a.shape,[(1250,805),(1254,805),(1254,848),(1250,848)])*.8,q); cola(a,poli(a.shape,[(1238,834),(1241,831),(1252,846),(1263,831),(1266,834),(1252,853)])*.8,q); sg('event0_16_0',a)
    a=carrega('event0_17_0')
    for b,l,c in (((350,425,585,550),list(S),40),((640,622,908,690),['Depósito'],40),((1340,411,1660,540),['Salão de','Apresentações'],38),((20,1335,245,1455),list(S),40)): halo(a,b,l,c)
    a=R('event0_17_0',[((235,115,325,180),['2.º Andar'],{'claro':1,'cap':36,'w':210,'c':(315,147)}),((215,455,305,520),['Térreo'],{'claro':1,'cap':36,'w':150,'c':(262,487)})],grava=False,a=a)
    troca(a,(1010,1020,1530,1190),["Quarto do","Ikompre'ensah"],SEU5,thr=120,claro=False,R=16,fecha=0,tex=.1,margem=(0,4)); troca(a,(980,1190,1210,1260),['Disjuntor'],SEU5,thr=180,R=8,fecha=0,tex=.1,margem=(0,4)); sg('event0_17_0',a)
    a=R('event1_04_0',[((180,440,455,510),['Cenário'],{'claro':1,'cap':42}),((1400,440,1675,510),['Cenário'],{'claro':1,'cap':42}),((180,570,790,645),['Passagem Subterrânea'],{'claro':1,'cap':42}),((1320,995,1615,1060),['Almofada'],{'cap':40})])
    a=carrega('event1_16_0'); halo(a,(1280,470,1685,555),['Bastidores'],52); halo(a,(1410,640,1650,725),['Palco'],52); troca(a,(1180,1230,1500,1330),['Almofadas'],SEU5,thr=120,claro=False,R=16,fecha=0,tex=.1); sg('event1_16_0',a)
    a=carrega('event2_08_0')
    for b,l in (((525,262,750,330),['Lanterna']),((1120,262,1345,330),['Lanterna']),((292,400,505,472),['Cortina']),((1355,400,1570,472),['Cortina']),((1105,695,1330,768),['Lanterna']),((515,690,745,815),['Lanterna','Quebrada'])): halo(a,b,l,40)
    troca(a,(1870,310,2048,385),['Fonte'],SEU5,thr=180,R=8,fecha=0,tex=.1); sg('event2_08_0',a)
    R('event2_08_1',[((1020,185,1265,258),['Esconderijo'],{'cap':42,'w':300,'c':(1172,221)}),((810,690,1050,765),['Fonte'],{'cap':48,'thr':.93}),((1145,755,1430,880),['Santuário','Interno'],{'claro':1,'cap':38,'w':240,'c':(1302,818)})])
    a=carrega('event3_03_0'); halo(a,(300,262,488,345),['Palco'],44); a=R('event3_03_0',[((495,245,765,380),['Camarim'],{'cap':44}),((1485,150,1730,285),['Entrada','de Serviço'],{'cap':42,'w':240}),((1080,395,1265,480),['Quintal'],{'cap':50,'w':270})],grava=False,a=a); sg('event3_03_0',a)
    a=carrega('event4_01_0'); halo(a,(270,362,500,432),['Entrada'],40); a=R('event4_01_0',[((465,675,722,745),['Balcão de Café'],{'cap':36,'w':300,'c':(622,710),'thr':.8,'d':6}),((1125,705,1355,775),['Estante'],{'cap':38}),((1578,565,1640,860),['Estantes'],{'cap':36,'ang':90,'w':290}),((505,1170,580,1235),['Elev.'],{'claro':1,'cap':36,'w':110})],grava=False,a=a); troca(a,(1195,1315,1390,1430),['Quarto do','Sargento'],SEU5,thr=150,claro=False,R=5,fecha=0,tex=.1,margem=(14,0)); sg('event4_01_0',a)
    R('event4_14_0',[((725,335,1070,408),['Sarcófago'],{'cap':46})])
    a=carrega('event4_15_0'); halo(a,(203,490,373,562),['Túmulo'],38); R('event4_15_0',[((1000,140,1285,335),['Aposentos','do Inga'],{'cap':46}),((950,718,1425,790),['Aposentos da Rayfa'],{'cap':46})],a=a)
    a=carrega('event5_02_0')
    for b,l in (((960,92,1105,165),['Salão']),((400,458,665,535),['Elevador']),((1380,458,1525,535),['Elevador','de Carga']),((505,705,690,780),['Cabine']),((1395,700,1565,775),['Porão'])): halo(a,b,l,42,**({'c':(1452,497)} if len(l)>1 else {}))
    R('event5_02_0',[((1290,70,1600,130),['Mirante'],{'claro':1,'cap':46})],a=a)
    a=carrega('event5_14_0'); halo(a,(505,355,728,470),['Lanterna','de Pegavaca'],32); halo(a,(1160,355,1372,470),['Lanterna','de Pegatouro'],32); mesa(a); R('event5_14_0',[((790,195,1095,275),['Mirante'],{'cap':46})],a=a)
if __name__=='__main__': tudo()

