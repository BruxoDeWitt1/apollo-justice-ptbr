# AA6: documentos grandes (bilhetes, contrato, caderno, e-mail, mapa)
from itens6 import *
from rotulos5 import desenha
import os; HD=int(os.environ.get('HD','0')); KA=F/'fot-seuratpron-m.otf'
def bil():
    n='event1_18_0'; a=carrega(n); a=apaga(a,cx(735,560,1375,810),k=25,d=2,t=18); K_=(84,78,62)
    for t,y in(('Pegue a câmera de vídeo',612),('depois que o Mr. Ério',698),('tombar.',783)): esc(a,t,755,y,1370,y,34,CEN,K_,esp=.1)
    sg(n,a)
    n='event1_32_0'; a=carrega(n); a=apaga(a,cx(340,50,1340,220),k=45,d=3,t=18); esc(a,'tombar.',380,178,1400,178,93,CEN,(88,82,64),esp=.1); sg(n,a)
    n='event1_19_0'; a=carrega(n); K_=(22,22,24); w=caixa(a.shape,(360,170,1790,335))|caixa(a.shape,(390,582,745,640))|caixa(a.shape,(390,812,815,868)); a[w&(lum(a)<250),:3]=255
    r=poli(a.shape,[(1024,400),(1345,400),(1560,555),(1540,612),(1440,612),(1130,612),(1130,574),(1024,574)]); t=carrega(n)
    tr=nd.label(lum(t)<200)[0]; a[r&(lum(a)<250),:3]=255
    # devolve a assinatura da Trucy e a linha
    lb,q=nd.label(lum(t)<215,np.ones((3,3))); s=poli(a.shape,[(1200,600),(1440,600),(1440,700),(1200,700)])
    b_=caixa(a.shape,(400,563,1715,572)); a[b_,:3]=20
    esc(a,'Os abaixo assinados declaram ter lido e',385,232,1735,232,40,CEN,K_,cheio=True); esc(a,'aceitam os termos e condições acima.',385,312,1700,312,40,CEN,K_,cheio=True); esc(a,'Parte A',400,625,745,625,38,CEN,K_,esp=.08); esc(a,'Parte B',400,855,745,855,38,CEN,K_,esp=.08)
    esc(a,'Ibopetti',1035,538,1440,538,92,W/'segoesc.ttf',(30,30,32),traco=.014,cis=.2); sg(n,a)
    n='event3_12_0'; a=carrega(n); a=apaga(a,cx(610,405,1420,745),k=45,d=3,t=26); K_=(62,52,42); esc(a,'Descansando',640,528,1290,532,84,SEG,K_,traco=.008); esc(a,'Não perturbe',668,705,1420,705,84,SEG,K_,traco=.008); sg(n,a)
    n='event5_17_0'; a=carrega(n); a=apaga(a,cx(595,470,1530,735),k=19,d=2,t=15); K_=(72,72,74)
    for t,y in(('Agarrar a Ellen na primeira',538),('chance e despachá-la do',626),('mirante.',713)): esc(a,t,614,y,1520,y,54,INK,K_,traco=.006,cis=.12)
    sg(n,a)
def livro_g():
    n='event2_23_0'; a=carrega(n); K_=(120,112,100)
    for b in((390,65,1650,165),(825,1065,1660,1280)): a=apaga(a,cx(*b),k=15,d=1,t=10)
    q=lambda t,x,y,x1: esc(a,t,x,y,x1,y,29,KA,(112,105,94))
    q('Depois vem o Rito da Água: a sacerdotisa entra na fonte vestida de Lady Kee\'ra,',402,107,1640); q('e o sumo sacerdote purifica tanto Lady Kee\'ra quanto a adaga dela.',402,149,1640)
    for i,t in enumerate(('A cerimônia termina com o Rito do Fogo, em que','a sacerdotisa circunda as chamas sagradas para','purificar a alma.')): q(t,835,1105+42*i,1640)
    for b,l,c in(((378,520,640,568),['Lua Cheia'],None),((1155,450,1470,503),['Área de Preparo'],(1335,477)),((888,515,1145,563),['Sumo Sacerdote'],(1010,540)),((1100,708,1325,758),['Sacerdotisa'],None),((815,895,1005,943),['Cortina'],None)): rot(a,b,l,33,c=c,fonte=W/'arialbd.ttf',maxw=330,corh=(236,230,216) if b[0]>400 else None)
    sg(n,a)
def rot(a,b,ls,cap,c=None,fonte=KA,maxw=None,ang=0,corh=None,cor=None,r=5,traco=0,lim=None,th=16):
    """rotulo escuro com halo claro sobre fundo qualquer: apaga letra+halo e reescreve"""
    x0,y0,x1,y1=b; sh=a.shape; L=lum(a); reg=caixa(sh,b) if isinstance(b,tuple) else b; J=(slice(y0-14,y1+15),slice(x0-14,x1+15)); p=a[J]; l=L[J]; rg=reg[J]; q=l[rg]; esc_=np.percentile(q,2); t=l<esc_+(np.median(q)-esc_)*.45; t&=nd.binary_erosion(rg,iterations=2); lb,_=nd.label(t,np.ones((3,3))); t=lb>0
    cor=np.median(p[t][:,:3],0) if cor is None else cor; an=nd.binary_dilation(t,iterations=5)&~nd.binary_dilation(t,iterations=1); corh_=np.median(p[an][:,:3],0) if corh is None else corh; m=nd.binary_dilation(t,iterations=8)&nd.binary_dilation(rg,iterations=3); m=nd.binary_closing(m,iterations=5); m[:2]=m[-2:]=0; m[:,:2]=m[:,-2:]=0; a[J]=preenche(p.copy(),m)
    al=desenha(sh,ls,c or ((x0+x1)/2,(y0+y1)/2),cap,maxw or (x1-x0),fonte=fonte,entre=1.5,ang=ang,traco=traco); d=nd.distance_transform_edt(al<.5); h=np.clip(r-d,0,1); 
    if lim is not None: al=al*lim; h=h*lim
    cola(a,h*.9,corh_); cola(a,al,cor); return a
def mapa():
    n='event5_18_0'; a=carrega(n); MB=dict(r=4,traco=.02)
    rot(a,(1143,770,1265,806),['Área de Descanso'],12.5,c=(1204,787),maxw=165,ang=174,**MB); rot(a,(1054,838,1176,874),['Área de Descanso'],12.5,c=(1112,856),maxw=165,ang=174,**MB); rot(a,(718,908,926,956),['Floresta da Serenidade'],13,c=(822,931),maxw=225,ang=174,**MB); sg(n,a)
    n='event5_18_1'; a=carrega(n); D='Área de Descanso'
    rot(a,(662,298,772,332),[D],12.5,maxw=155,**MB); rot(a,(785,464,937,499),['Praça do Dirigível'],13,maxw=165,**MB); lim=np.zeros(a.shape[:2]); lim[:,:1018]=1; rot(a,(888,543,1020,579),['Torre Arco-Íris'],14,c=(966,561),maxw=150,lim=lim,**MB); rot(a,(686,596,770,663),['Museu','Touro-Íris'],13,maxw=110,**MB)
    rot(a,(1186,263,1307,296),[D],13,c=(1240,280),maxw=150,**MB); rot(a,(1086,324,1205,357),[D],13,c=(1140,341),maxw=150,**MB); rot(a,(1460,212,1694,252),['Floresta da Serenidade'],15,ang=-2,maxw=236,**MB); rot(a,(1470,742,1621,777),['Roda-Gigante'],14,**MB); rot(a,(1575,844,1758,879),['Cais Turístico'],14.5,**MB); rot(a,(1222,855,1290,887),['Lago'],15,**MB)
    a=apaga(a,[(1052,1080),(1295,1096),(1295,1150),(1050,1133)],k=35,d=2,t=30); esc(a,'Parque Engrenelli',1056,1121,1286,1135,24,W/'timesbd.ttf',(26,20,18),cheio=True); sg(n,a)
def email():
    for n,k in[(('event4_29_0',1),('event4_29_0_hd',2))[HD]]:
        try: a=carrega(n)
        except IndexError: print('sem',n); continue
        c=lambda *v:tuple(x*k for x in v); K_=(38,36,36); L=lum(a)
        def limpaq(b):
            r=caixa(a.shape,c(*b)); q=a[r][:,:3]; a[r,:3]=np.median(q,0)
        for b in((1350,112,1880,248),(1025,250,1820,318),(1025,380,1880,575),(1025,618,1950,756),(696,120,900,168),(696,222,900,272),(696,325,900,375),(696,428,900,478),(696,530,900,580)): limpaq(b)
        tb=caixa(a.shape,c(815,2,1690,28)); a[tb,:3]=np.median(a[tb][:,:3],0)
        def w(t,x,y,x1,cap,al='e',cor=K_): esc(a,t,*c(x,y,x1,y,cap),KA,cor,alin=al)
        w('Para : PIT-711@nmail',1360,164,1880,38); w('De : Dr_Logico',1360,234,1880,38); w('Assunto : Relatório da Pesquisa',1030,303,1990,46)
        for t,y in(('Decifrei os padrões,',428),('mas ainda não desvendei o enigma.',494),('O orbe de cristal opaco é a chave.',560),('> Dr. Lógico,',667),('> Como anda a sua pesquisa?',735)): w(t,1032,y,1990,37)
        for t,y in(('Entrada',156),('Saída',260),('Rascunhos',362),('Spam',465),('Excluídos',567)): w(t,700,y,890,28)
        for t,x in(('Atualizar',868),('Novo',1141),('Responder',1260),('Resp. a Todos',1386),('Encaminhar',1504),('Excluir',1630)): w(t,x-58,23,x+58,14,'c',(70,40,20))
        sg(n,a)
def caderno():
    for n,k in[(('event4_02_0',1),('event4_02_0_hd',2))[HD]]:
        try: a=carrega(n)
        except IndexError: print('sem',n); continue
        c=lambda P_:[(x*k,y*k) for x,y in P_]; K_=(44,42,38)
        a=apaga(a,c([(1052,188),(1700,265),(1935,345),(1925,560),(1836,1100),(1540,1098),(1500,1010),(895,915),(1030,300)]),k=21*k,d=2*k,t=26)
        for t,x,y in(('Quando dragão e tigre lutarem',1052,240),('Da fundadora a proteção virá',1040,305),('Quando a borboleta abraçar a mitamah',1010,433),('A graça do orbe se concederá',998,500),('Oferece as tuas preces, ardentes como o fogo,',968,634),('E só então a Santa Mãe voltará',953,700),('Em toda a sua glória descerá',922,836),('E o maior dos poderes concederá',910,903)):
            f=ImageFont.truetype(str(KA),200); wd=min(f.getlength(t)*44/143*.80,880); esc(a,t,x*k,y*k,(x+wd)*k,(y+wd*.127)*k,44*k,KA,K_,cheio=True,cis=.05)
        a=apaga(a,c([(195,555),(845,590),(845,770),(185,755)]),k=31*k,d=2*k,t=26); esc(a,'Padrão de mitamah da',212*k,620*k,838*k,655*k,46*k,INK,(48,48,24),traco=.012); esc(a,"fundação de Khura'in",202*k,708*k,838*k,743*k,46*k,INK,(48,48,24),traco=.012)
        a=apaga(a,c([(888,1175),(1640,1115),(1745,1130),(1760,1279),(888,1279)]),k=21*k,d=2*k,t=14); G_=(140,138,136); s=-.1
        def g(t,x,y): esc(a,t,x*k,y*k,(x+840)*k,(y+840*s)*k,38*k,INK,G_,traco=.006)
        g('O "enigma"',960,1242); g('a fundadora',1265,1211); g('volta e concede poder espiritual.',935,1303)
        ar=lambda P_:poli(a.shape,c(P_)); m=ar([(1190,1202),(1246,1196),(1246,1200),(1190,1206)])|ar([(1230,1186),(1250,1197),(1248,1200),(1228,1190)])|ar([(1250,1197),(1234,1212),(1231,1209),(1247,1195)]); cola(a,nd.gaussian_filter(m.astype(float),.6),G_); sg(n,a)
def parede():
    n='event1_12_0'; a=carrega(n); T=('Um dia eu também','vou estourar!','Vocês vão ver','só!'); o=a.copy(); PR=W/'segoeprb.ttf'
    a=apaga(a,[(0,150),(160,80),(200,120),(205,268),(120,310),(0,300)],k=25,d=2,t=5)
    for t,(x,y,x1,y1),cp in zip(T,((4,172,176,106),(12,228,190,158),(48,284,200,214),(118,302,205,262)),(24,24,24,22)): esc(a,t,x,y,x1,y1,cp,PR,(20,15,8))
    sg(n,a); n='event1_33_0'; a=carrega(n); o=a.copy(); a=apaga(a,[(356,478),(540,425),(575,440),(575,610),(470,610),(356,530)],k=21,d=2,t=2.2); par=(lum(nd.grey_closing(o,(21,21,1)))<22)&(o[...,2]<40); a[~par]=o[~par]
    b=a.copy()
    for t,(x,y,x1,y1),cp in zip(T,((410,490,548,442),(414,532,565,474),(440,570,566,516),(500,582,572,550)),(19,19,19,18)): esc(b,t,x,y,x1,y1,cp,PR,(3,5,9))
    a[par]=b[par]; sg(n,a)
if __name__=='__main__':
    import sys
    for f in sys.argv[1:]: globals()[f]()
