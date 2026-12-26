# AA6: miniaturas das provas (512x512)
from cartazes6 import *
from rotulos5 import R,nome,SEU5
from plantas6 import halo,carrega,sg
INK=W/'Inkfree.ttf'; CEN=W/'CENSCBK.TTF'; SEG=W/'segoepr.ttf'; IT=W/'timesbi.ttf'
def apaga(a,pol,t=22,k=17,d=1,claro=False,extra=None):
    r=poli(a.shape,pol) if not isinstance(pol,np.ndarray) else pol; y,x=np.nonzero(r); g=2*k+12; J=(slice(max(0,y.min()-g),y.max()+g),slice(max(0,x.min()-g),x.max()+g)); o=a.copy(); o[J]=apaga_(a[J],r[J],t,k,d,claro,extra); return o
def apaga_(a,pol,t=22,k=17,d=1,claro=False,extra=None):
    """apaga tinta escura (ou clara) dentro do poligono, por contraste com a vizinhanca"""
    sh=a.shape; r=poli(sh,pol) if not isinstance(pol,np.ndarray) else pol; L=lum(a); f=(nd.grey_closing(L,(k,k))-L) if not claro else (L-nd.grey_opening(L,(k,k))); m=r&(f>t)
    if extra is not None: m|=r&extra(a)
    m=nd.binary_dilation(m,iterations=d)&nd.binary_dilation(r,iterations=2); o=a.copy(); y,x=np.nonzero(m)
    if len(y)==0: return o
    J=(slice(max(0,y.min()-3),y.max()+4),slice(max(0,x.min()-3),x.max()+4)); tx=a[...,:3]-nd.gaussian_filter(a[...,:3],(3,3,0)); po=r&~nd.binary_dilation(m,iterations=2); s=tx[po].std() if po.sum()>40 else 0; o[J]=preenche(o[J],m[J]); g=nd.gaussian_filter(np.random.RandomState(3).normal(0,1,sh[:2]),.7); o[m,:3]+=(g[m]*min(s,5)*1.3)[:,None]; return o
def cx(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def esc(a,t,x0,y0,x1,y1,cap,fonte,cor,traco=0,cis=0,esp=0,perp=None,cheio=False,alfa=1,alin='e'):
    f=ImageFont.truetype(str(fonte),200); H=-f.getbbox('H',anchor='ls')[1]; D=np.hypot(x1-x0,y1-y0); w=(f.getlength(t)+esp*200*len(t))*cap/H; w=D if cheio else min(w,D); e=np.array([x1-x0,y1-y0])/D; O=np.array([x0,y0],float)+e*(0 if alin=='e' else (D-w)/2 if alin=='c' else D-w); return cola(a,linha(a.shape,t,fonte,O,O+e*w,cap,esp=esp,traco=traco,cis=cis,perp=perp)*alfa,cor)
def q4(a,t,fonte,q,cor,traco=0,esp=0): m,_,_=flat(t,fonte,traco,esp=esp); return cola(a,quad(a.shape,m,q),cor)
def mini():
    h=dict(r=3,ap=11)
    for n in('item0_03_0','item0_03_1'):
        a=carrega(n)
        if n[-1]=='1': halo(a,(190,125,300,143),["Quarto do"],9,**h,c=(262,133)); halo(a,(262,142,336,161),["Ikompre'ensah"],9.5,**h,maxw=100)
        else: halo(a,(262,142,336,161),['Quarto'],10,**h)
        halo(a,(90,230,155,268),['Sala do','Tesouro'],9.5,**h); halo(a,(170,288,245,308),['Depósito'],10,**h); halo(a,(370,228,460,268),['Salão de','Apresentações'],9.5,**h,maxw=96)
        it=[((55,142,86,164),['2.º'],{'claro':1,'cap':12,'d':2}),((50,240,82,262),['Térreo'],{'claro':1,'cap':10,'d':2,'w':42,'c':(66,251)})]
        if n[-1]=='1': it.append(((300,297,360,316),['Disjuntor'],{'claro':1,'cap':10,'d':2,'w':64,'c':(332,307)}))
        sg(n,R(n,it,grava=False,a=a))
    R('item1_01_0',[((40,236,122,258),['Cenário'],{'claro':1,'cap':11,'d':2,'thr':.4}),((385,236,466,258),['Cenário'],{'claro':1,'cap':11,'d':2,'thr':.4}),((38,272,218,297),['Passagem Subterrânea'],{'claro':1,'cap':12,'d':2})])
    a=carrega('item2_31_0')
    for b,l in(((142,184,208,206),['Lanterna']),((312,184,375,206),['Lanterna']),((74,224,140,246),['Cortina']),((376,224,440,246),['Cortina']),((302,308,372,332),['Lanterna']),((136,308,206,346),['Lanterna','Quebrada'])): halo(a,b,l,9.5,**h)
    sg('item2_31_0',R('item2_31_0',[((228,190,284,212),['Fonte'],{'cap':11,'thr':.9,'d':2})],grava=False,a=a))
    a=carrega('item3_05_0'); halo(a,(76,190,132,212),['Palco'],11,**h)
    sg('item3_05_0',R('item3_05_0',[((130,180,212,220),['Camarim'],{'cap':11,'d':2,'thr':.86}),((292,226,352,250),['Quintal'],{'cap':12,'d':2,'thr':.86}),((411,152,482,196),['Entrada','de Serviço'],{'cap':10,'d':2,'thr':.86,'w':68})],grava=False,a=a))
    a=carrega('item4_01_0'); halo(a,(66,208,136,230),['Entrada'],10.5,**h)
    sg('item4_01_0',R('item4_01_0',[((126,298,202,320),['Balcão de Café'],{'cap':9.5,'d':2,'thr':.86,'w':74,'c':(169,309)}),((312,306,382,328),['Estante'],{'cap':10.5,'d':2,'thr':.86}),((440,264,463,364),['Estantes'],{'cap':10,'ang':90,'w':90,'d':2,'thr':.86})],grava=False,a=a))
    R('item4_16_0',[((200,210,304,234),['Sarcófago'],{'cap':11.5,'d':2,'thr':.86})])
def papeis():
    # letra da cerimonia
    n='item0_08_0'; a=carrega(n); a=apaga(a,[(155,292),(375,232),(425,312),(428,372),(232,436),(188,408)],k=21,d=2); K_=(22,18,16); esc(a,'Canção da Cerimônia',168,318,372,257,17,W/'arialbd.ttf',K_,cheio=True)
    for t,x0,y0,x1 in(('Quando dragão e tigre lutarem',206,337,372),('Da fundadora a proteção virá',200,366,385),('Quando a borboleta abraçar a mitamah',196,398,412),('A graça do orbe se concederá',228,419,408)): esc(a,t,x0,y0,x1,y0-(x1-x0)*.31,9,W/'arial.ttf',K_)
    sg(n,a)
    # contrato
    n='item1_10_0'; a=carrega(n); o=a.copy(); a=apaga(a,[(132,38),(474,60),(410,350),(77,322),(115,130)],k=25,d=1); a=apaga(a,[(74,372),(160,382),(158,397),(72,387)],k=15); a=apaga(a,[(60,424),(166,436),(164,453),(58,440)],k=15); K_=(20,20,22)
    # linhas de assinatura preservadas
    a=apaga(a,[(226,346),(305,358),(345,392),(345,408),(249,398),(240,384),(226,381)],k=25,d=1)
    for (x0,y0,x1,y1) in((80,370.5,382,400),(66,424,371,455)):
        for T in[linha(a.shape,'—',W/'arial.ttf',(0,0),(1,0),1)]: pass
        m=poli((512*4,512*4),[(x0*4,y0*4-3),(x1*4,y1*4-3),(x1*4,y1*4+3),(x0*4,y0*4+3)]).reshape(512,4,512,4).mean((1,3)); a[...,:3]=np.where((m>0)[...,None],np.minimum(a[...,:3],a[...,:3]*(1-m[...,None])+20*m[...,None]),a[...,:3])
    esc(a,'Contrato de Apresentação',139,76,462,96,23,IT,K_)
    s=lambda t,x0,y0,x1,c=8.2,f=CEN,sl=.066,**k: esc(a,t,x0,y0,x1,y0+(x1-x0)*sl,c,f,K_,**k)
    s('Este contrato é firmado entre a TV Tomada 2 ("parte A")',148,102,438,7); s('e Trucy Wright ("parte B").',148,116,350,7)
    s('Artigo 1:',126,146,186,8,W/'timesbd.ttf',esp=.03)
    for t,x,y in(('A parte A pagará todas as despesas',190,151),('do show de mágica. A parte B cederá',187,165),('à parte A todos os direitos de',183,179),('transmissão do programa.',180,193)): s(t,x,y,434)
    s('Artigo 2:',111,213,172,8,W/'timesbd.ttf',esp=.03)
    for t,x,y in(('Se, por culpa da parte B, o show for',174,218),('cancelado, no todo ou em parte,',170,232),('a parte B pagará três milhões de',167,246),('dólares de indenização à parte A.',163,260)): s(t,x,y,424)
    s('Os abaixo assinados declaram ter lido e',96,295,408,9.6,sl=.088); s('aceitam os termos e condições acima.',90,315,398,9.6,sl=.088); s('Parte A',77,384,150,8.6,sl=.1); s('Parte B',63,437,150,8.6,sl=.1); esc(a,'Ibopetti',230,378,308,386,17,W/'segoesc.ttf',K_,cis=.25); sg(n,a)
    # capa do roteiro da Bonny
    n='item1_11_0'; a=carrega(n); a=apaga(a,[(105,150),(130,122),(300,92),(340,96),(345,140),(130,212)],k=31,d=2); K_=(28,30,38); q4(a,'Trucy na',W/'BERNHC.TTF',[(126,131),(222,107),(227,125),(131,149)],K_); q4(a,'Terra dos Gramarye',W/'BERNHC.TTF',[(114,158),(324,103),(337,137),(126,192)],K_)
    b=carrega(n); r=poli(a.shape,[(185,192),(305,160),(312,200),(200,225)])&~poli(a.shape,[(185,192),(300,160),(300,163),(190,194)]); a[r]=b[r]; sg(n,a)
    # disco
    n='item1_15_0'; a=carrega(n); verm=lambda v:(v[...,0]>v[...,1]*1.25)&(v[...,0]>v[...,2]*1.25)&(v[...,0]>120); a=apaga(a,cx(95,205,470,400),t=999,d=3,extra=verm); V=(222,24,22); esc(a,'GRAVADO',112,392,352,303,36,W/'segoeprb.ttf',V,cheio=True,cis=.1); esc(a,'27/4',352,288,456,272,46,W/'segoeprb.ttf',V,cheio=True,cis=.1); sg(n,a)
    # bilhete para a Bonny
    n='item1_18_0'; a=carrega(n); a=apaga(a,[(105,205),(430,225),(420,310),(290,345),(85,325)],k=17,d=1); K_=(74,66,52)
    for t,x,y,x1 in(('Pegue a câmera de vídeo',114,236,424),('depois que o Mr. Ério',105,272,414),('tombar.',97,309,300)): esc(a,t,x,y,x1,y+(x1-x)*.06,12.5,CEN,K_,esp=.1)
    sg(n,a)
    n='item1_21_0'; a=carrega(n); a=apaga(a,[(98,175),(325,100),(345,205),(300,236),(180,262),(150,240)],k=41,d=2); K_=(38,38,40); esc(a,'Roteiro da',112,206,328,138,27,W/'arialbd.ttf',K_); esc(a,'Pegadinha',138,247,340,181,34,W/'arialbd.ttf',K_,cheio=True); sg(n,a)
    n='item1_22_0'; a=carrega(n); r=poli(a.shape,[(225,325),(330,318),(372,305),(392,305),(390,370),(385,402),(225,402)]); w=lambda v:(v[...,1]>95)&(v[...,2]>95)&(v[...,0]>150); a=apaga(a,r,t=999,d=5,extra=w); BR=(236,226,224); AR=W/'ariblk.ttf'
    q4(a,'O',AR,[(236,348),(283,347),(283,393),(240,394)],BR); q4(a,'G',AR,[(290,344),(334,335),(332,383),(291,391)],BR); q4(a,'O',AR,[(341,332),(378,320),(368,369),(339,380)],BR); sg(n,a)
def livro():
    n='item2_01_0'; a=carrega(n); a=apaga(a,[(66,168),(120,140),(180,130),(203,130),(213,152),(205,160),(150,160),(100,175),(68,195)],k=25,d=1); a=apaga(a,[(268,108),(340,94),(372,96),(374,112),(320,120),(270,130)],k=21,d=1); K_=(30,24,22)
    m,_,_=flat('Ritos do Santuário Interno',W/'timesbd.ttf',.01); cola(a,envelope(a.shape,m,[66,100,140,175,208],[172,152,141,136,135],[193,171,159,154,154]),K_); m,_,_=flat('Um Espaço Sagrado',W/'timesbd.ttf',.01); cola(a,envelope(a.shape,m,[270,305,340,372],[114,104,98,97],[130,119,112,110]),K_); sg(n,a)
def outros():
    n='item3_03_0'; a=carrega(n); K_=(34,28,24); G_=W/'arialbd.ttf'
    a=apaga(a,[(44,162),(92,148),(99,172),(48,190)],k=21,t=14,d=2); a=apaga(a,[(75,182),(196,150),(202,165),(80,200)],k=21); a=apaga(a,[(222,122),(262,112),(290,130),(292,142),(224,160)],k=13)
    esc(a,'*ª',50,180,92,169,9,G_,K_); esc(a,'Hora do Tornado',80,196,202,163,13,G_,K_,cheio=True); esc(a,'Ingresso',230,128,262,119,6.5,G_,K_); esc(a,'*ª',234,138,262,130,6.5,G_,K_); esc(a,'Hora do Tornado',224,154,290,136,7.5,G_,K_,cheio=True)
    a=apaga(a,[(338,110),(392,112),(392,162),(338,160)],k=31,d=2); esc(a,'Sr.',352,118,344,162,33,INK,(26,20,14),traco=.03,cheio=True)
    a=apaga(a,[(215,405),(385,368),(404,394),(300,432),(232,444)],k=31,d=2); esc(a,'Tufan Tornado',232,428,392,390,21,INK,(52,52,54),traco=.004,cis=.15); sg(n,a)
    n='item3_04_0'; a=carrega(n); K_=(38,34,30); TB=W/'timesbd.ttf'
    a=apaga(a,[(130,182),(300,130),(318,174),(150,226)],k=31,d=2); esc(a,'Escritura',146,208,306,160,27,TB,K_,cheio=True)
    a=apaga(a,[(168,254),(255,230),(260,242),(172,268)],k=15); esc(a,'Certifica-se que',173,263,258,241,8.5,TB,K_); a=apaga(a,[(146,276),(215,257),(218,266),(150,286)],k=13); esc(a,'Sr. Sarraceno Trigo',150,283,224,263,7,TB,K_)
    a=apaga(a,[(303,338),(430,298),(442,334),(368,384),(322,390)],k=17); 
    for i,t in enumerate(('LAVRADO e assinado','neste Cartório de','Registro de Imóveis.')): esc(a,t,312+i*8,346+i*15,440,346+i*15-(128-i*8)*.27,8.5,W/'times.ttf',(60,54,48),traco=.01)
    a=apaga(a,[(372,410),(428,392),(431,402),(376,421)],k=11); esc(a,'Tabelião',385,415,430,402,7,W/'times.ttf',(60,54,48),traco=.01); sg(n,a)
    n='item3_08_0'; a=carrega(n); a=apaga(a,cx(60,140,395,285),k=21,d=2,t=26); K_=(52,42,34); esc(a,'Descansando',76,193,300,200,30,SEG,K_); esc(a,'Não perturbe',92,268,380,268,31,SEG,K_); sg(n,a)
    n='item4_02_0'; a=carrega(n); a=apaga(a,[(216,128),(420,158),(416,200),(335,250),(195,215)],k=35,d=2); K_=(24,20,20); MK=W/'segoeprb.ttf'; esc(a,'Anotações',207,158,402,191,29,MK,K_,cheio=True); esc(a,'da Pesquisa',196,206,372,236,24,MK,K_,cheio=True); sg(n,a)
    n='item4_05_0'; a=carrega(n); a=apaga(a,[(155,138),(410,165),(420,240),(405,285),(255,305),(70,280),(100,175)],k=21,d=1,t=30); a=apaga(a,[(235,342),(400,362),(396,408),(235,390)],k=21,d=1,t=30); K_=(24,24,28)
    for t,x,y,x1,c in(('Acordo de Entrega do Orbe',165,163,402,16),('Concordo em entregar o Orbe',104,200,410,16),('da Fundadora aos Dragões Rebeldes',94,232,404,15),('se eu não sofrer nenhum mal.',84,266,390,16),('Dr. Arqueu Lógico',240,367,392,16)): esc(a,t,x,y,x1,y+(x1-x)*.135,c,INK,K_,traco=.008,cis=.08)
    sg(n,a)
    n='item4_34_0'; a=carrega(n); ou=lambda v:(v[...,0]>v[...,1]*.98)&(v[...,0]>v[...,2]*1.5)&(v[...,0]>95); b=a.copy(); a=apaga(a,[(180,265),(290,280),(286,297),(170,284)],t=999,d=2,extra=ou); a=apaga(a,[(218,286),(238,289),(236,300),(214,298)],t=999,d=2,extra=ou); a=apaga(a,[(82,324),(300,350),(290,382),(70,355)],t=999,d=2,extra=ou)
    for dx,c in((1,(24,52,14)),(0,(226,190,66))): up=(.34,-.94); esc(a,'Reino',196+dx,281+dx,276+dx,291+dx,14,W/'BOOKOSB.TTF',c,perp=up); esc(a,'de',220+dx,297+dx,242+dx,300+dx,7,W/'BOOKOSB.TTF',c,perp=up); esc(a,'PASSAPORTE',80+dx,347+dx,292+dx,373+dx,22,W/'BOOKOS.TTF',c,traco=.012,perp=up,cheio=True)
    sg(n,a)
def outros2():
    n='item5_13_0'; a=carrega(n); a=apaga(a,cx(46,74,455,186),k=45,d=2,t=20); K_=(34,34,36); FT=W/'framd.ttf'; b=carrega(n); r=poli(a.shape,cx(355,140,456,186)); a[r]=b[r]; esc(a,'Herdeira da LATI',52,121,448,121,33,FT,K_,cheio=True); esc(a,'Morre em Acidente',52,176,345,176,33,FT,K_,cheio=True); a=apaga(a,cx(364,260,448,276),k=13,t=15); esc(a,'Selena Engrenelli',362,272,452,272,8,W/'arialbd.ttf',K_,alin='c'); sg(n,a)
    n='item5_18_0'; a=carrega(n); L=lum(a); r_=poli(a.shape,[(190,60),(480,110),(400,325),(330,335),(90,330),(130,230)]); lb,q=nd.label((L<130)&(a[...,3]>200),np.ones((3,3))); m=np.zeros(L.shape,bool)
    for k_,o in enumerate(nd.find_objects(lb),1):
        h_,w_=o[0].stop-o[0].start,o[1].stop-o[1].start; c_=lb[o]==k_; y_,x_=(o[0].start+o[0].stop)//2,(o[1].start+o[1].stop)//2
        if r_[y_,x_] and w_<190 and not(w_>85 and h_<18): m[o]|=c_
    m=nd.binary_dilation(m,iterations=3); a=apaga(a,r_&m,t=-999,d=0); K_=(16,14,14)
    esc(a,'Trocar',204,182,384,204,38,INK,K_,traco=.02); esc(a,'pela que está',150,243,384,262,28,INK,K_,traco=.012); esc(a,'no',178,310,226,315,27,INK,K_,traco=.012); esc(a,'porão',240,316,356,326,28,INK,K_,traco=.012); sg(n,a)
    n='item5_21_0'; a=carrega(n); lat(a,(247,277),(296,256),16,(20,52,140)); a=apaga(a,[(238,356),(394,268),(406,286),(250,378)],k=15,t=14); esc(a,'CAPELA VOADORA',250,369,400,290,8,W/'arialbd.ttf',(150,150,152),esp=.16,cheio=True); sg(n,a)
    n='item5_28_0'; a=carrega(n); a=apaga(a,[(80,174),(420,200),(436,235),(425,275),(200,302),(62,285)],k=13,d=1,t=14); K_=(66,66,68)
    for t,x,y,x1 in(('Agarrar a Ellen na primeira',88,205,418),('chance e despachá-la do',79,240,420),('mirante.',70,274,300)): esc(a,t,x,y,x1,y+(x1-x)*.075,18.5,INK,K_,cis=.12)
    sg(n,a)
def folheto():
    n='item5_01_0'; a=carrega(n); sh=a.shape; gold=lambda v:((v[...,0]>v[...,2]+25)&(v[...,0]>90))|(lum(v)<95); r=poli(sh,[(212,66),(330,76),(476,122),(448,215),(355,206),(170,140)])
    a=limpo(n,r,gold,2,a=a); a=limpo(n,poli(sh,[(212,146),(345,186),(345,200),(212,158)]),lambda v:lum(v)>225,2,a=a)
    a=apaga(a,[(206,140),(350,182),(368,200),(350,204),(206,162)],k=9,t=8,claro=True); BR=W/'BRUSHSCI.TTF'
    for t,O,X,cap in(('Casamento',(214,107),(446,161),29),('no Dirigível',(196,133),(424,193),23)):
        M=linha(sh,t,BR,O,X,cap,traco=.008); logo(a,M,grad((255,226,120),(240,180,40),(205,130,20)),[(4,4,(40,28,30),.85),(2,1,(110,62,10))],bisel=2)
    esc(a,'— Celebre a Aventura do Amor —',218,157,346,196,4.8,W/'arial.ttf',(255,255,255))
    a=apaga(a,[(236,196),(286,212),(284,222),(234,204)],k=9,t=14); esc(a,'CAPELA VOADORA',235,199.5,303,222.5,5.5,W/'timesbd.ttf',(45,75,110),cheio=True)
    a=apaga(a,[(120,376),(224,416),(222,428),(118,388)],k=9,t=14,claro=True); esc(a,'Linhas Aéreas Touro-Íris',122,385,222,424,5,W/'arialbd.ttf',(255,235,235)); sg(n,a)
if __name__=='__main__':
    import sys
    for f in sys.argv[1:]: globals()[f]()
