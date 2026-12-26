# AA6: texturas dos modelos 3D e telas da TV
from docs6 import *
import sys
IM=W/'impact.ttf'; AB=W/'arialbd.ttf'; AR=W/'arial.ttf'
def sobre(a,al,c):
    """camada c com alfa al sobre textura transparente"""
    A=a[...,3]/255; N=al+A*(1-al); c=np.broadcast_to(np.asarray(c,float),a.shape[:2]+(3,)); a[...,:3]=np.where(N[...,None]>1e-4,(c*al[...,None]+a[...,:3]*(A*(1-al))[...,None])/np.maximum(N,1e-4)[...,None],a[...,:3]); a[...,3]=N*255
def letras(a,M,fill,bordas):
    d=nd.distance_transform_edt(M<.5)-M
    for r,s,c in bordas: sobre(a,np.clip((r+s-d)/max(s,1),0,1),c)
    if callable(fill):
        y,x=np.nonzero(M>.02); J=np.zeros(a.shape[:2]+(3,)); J[y.min():y.max()+1,x.min():x.max()+1]=fill((y.max()+1-y.min(),x.max()+1-x.min())); fill=J
    sobre(a,M,fill)
def tv():
    n='22_ev4012_10'; a=carrega(n); sh=a.shape; o=a.copy()
    for b in((0,0,1024,275),(0,276,620,450),(80,452,360,585)): a[b[1]:b[3],b[0]:b[2]]=(255,255,255,0)
    AN=W/'ARIALN.TTF' if (W/'ARIALN.TTF').exists() else AR
    for t,x,y,x1,cap in(('Notícia Urgente',10,79,602,61),('Pol Ítico é preso por homicídio',10,166,1010,61),('e perde a vitória nas eleições.',10,251,812,61),('Pol',102,496,180,30),('Ítico',102,570,330,57)):
        M=poe(sh,t,AR,x,x1,y,cap,traco=.022); letras(a,M,(255,255,255),[(5,1,(20,20,20))])
    M=quad(sh,flat('ELEITO',W/'ariblk.ttf',.0)[0],[(76,300),(574,300),(546,430),(48,430)]); letras(a,M,grad((255,110,0),(255,150,0),(255,250,0),(255,150,0),(255,110,0)),[(13,1,(255,255,255)),(5,1,(15,15,15))])
    # tarja da apuracao: cada linha recebe a cor sem letra
    x0,x1=505,984; Lb=o[492:568]; L1=np.median(Lb[:,496:501],1); L2=np.median(Lb[:,988:992],1); a[470:492,488:1010]=(255,255,255,0); t_=np.linspace(0,1,x1-x0)[None,:,None]; a[492:568,x0:x1]=L1[:,None]*(1-t_)+L2[:,None]*t_
    M=poe(sh,'Resultado da Eleição',AB,512,978,551,46,alin='c'); letras(a,M,(255,255,255),[(4,1,(30,60,190))]); sg(n,a)
def nota():
    LI=lambda a,T,k,cor,sup=None: [esc(a,t,x*k[0]+k[1],y*k[0]+k[2],x1*k[0]+k[1],y1*k[0]+k[2],cp*k[0],INK,cor,traco=.01,cis=.1) for t,x,y,x1,y1,cp in T]
    T4=(('O Dumas levou a Ellen',28,112,455,48,36),('pro mirante',125,182,430,138,38)); T5=(('Eu golpeei e',35,150,380,60,46),('matei o Dumas',122,215,450,128,44))
    for n,T in(('gs6_note_p04_bm_hq_nomip',T4),('gs6_note_p05_bm_hq_nomip',T5)): a=carrega(n); a[:260,:,:3]=0; LI(a,T,(1,0,0),(150,0,0)); sg(n,a)
    n='gs6_note06_bm_hq_nomip_stamp'; a=carrega(n); a[150:900,700:1400,:3]=0; k=460/512*1.0; LI(a,T4,(k,772,180),(148,0,0)); LI(a,T5,(k,845,612),(148,0,0)); sg(n,a)
    n='gs6_note02_bm_hq_nomip'; a=carrega(n); r=poli(a.shape,[(1640,1835),(2047,1740),(2047,2047),(1790,2047),(1640,1970)]); L=lum(a); m=r&(nd.grey_closing(L,(25,25))-L>46); m=nd.binary_dilation(m&~nd.binary_opening(m,np.ones((1,45))),iterations=3); a=preenche(a,m); LI(a,T5,(1.27,1625,1768),(62,54,48)); a=apaga(a,[(918,1575),(1100,1570),(1105,1645),(918,1650)],t=40,k=35,d=2); esc(a,'LATI',928,1641,1086,1636,45,W/'timesbd.ttf',(28,26,24),cheio=True); sg(n,a)
def placa():
    n='gs6_bg0110_06_bm'; a=carrega(n); a=apaga(a,cx(415,755,995,895),t=25,k=61,d=3); M=poe(a.shape,'Porão',AB,425,985,868,96,alin='c'); cola(a,M,(5,5,5)); sg(n,a)
    b=carrega('sword_stand__gs6_bg0110_06_bm'); print('igual?',np.abs(b-carrega(n)).max()); 
    if np.abs(b-carrega(n)).max()<1: sg('sword_stand__gs6_bg0110_06_bm',a)
    n='chr114_band_bm_nomip_eng'; a=carrega(n); r=caixa(a.shape,(55,68,462,156)); m=nd.binary_dilation(r&(a[...,1]>105),iterations=3); a[...,:3]=preenche(a,m)[...,:3]; M=quad(a.shape,flat('PERÍCIA',W/'framd.ttf' if 0 else AB)[0],[(75,50),(440,50),(440,152),(75,152)]); cola(a,M,(255,212,48)); sg(n,a)
def cartoes():
    for n in('chr203_k1_bm_nomip_eng','chr450_k1_bm_nomip_eng'):
        a=carrega(n)
        for b,(t1,t2) in zip(((30,72,430,232),(540,72,940,232),(30,405,430,570),(540,405,940,570),(30,745,430,915)),(('PENSA NA','AUDIÊNCIA!'),('DIZ UMA','BESTEIRA!!'),('MANDA UMA','PATADA!'),('CONTA','TUDO!'),('ISSO,','CONTINUA...'))):
            a=apaga(a,cx(*b),t=14,k=41,d=3); x,y=b[0],b[1]
            for i,t in enumerate((t1,t2)): esc(a,t,x+22+i*8,y+64+i*76,x+392,y+58+i*76,46,INK,(14,14,14),traco=.035)
        sg(n,a)
    n='chr203_k2_bm_nomip_eng'; a=carrega(n)
    for b in((228,2,506,46),(228,50,506,106),(228,108,506,160),(245,180,360,200),(300,220,478,250),(300,380,440,396)):
        a=apaga(a,cx(*b),t=9,k=25,d=1)
    MO=W/'consola.ttf'; D=(25,25,30)
    for t,y,c in(('TV Tomada 2',26,12),('Produtor',44,12),('Tel.: (33X) 825-3288',122,9),('Rua Famosa, 123',138,9),('Los Angeles, CA 90210',153,9)): esc(a,t,235,y,500,y,c,MO,D,alin='c',traco=.02)
    esc(a,'ROGER IBOPETTI',238,98,498,98,34,W/'framd.ttf' if 0 else W/'GILSANUB.TTF' if 0 else AR,(10,10,12),alin='c',traco=.02)
    esc(a,'Cartão de crédito',268,193,372,193,9,AB,(70,50,10)); esc(a,'CARTÃO OURO',311,242,473,242,17,W/'timesbd.ttf',(70,45,5),cheio=True); esc(a,'Tomada 2',312,395,425,395,11,MO,(125,125,130),alin='c',traco=.01); sg(n,a)
def soba():
    n='chr210_skb_bm_nomip_eng'; a=carrega(n); r=poli(a.shape,[(128,258),(222,138),(262,160),(262,330),(192,408),(150,392),(128,320)]); L=lum(a); s=a[...,:3].max(-1)-a[...,:3].min(-1); m=nd.binary_dilation(r&((L<75)|((L>195)&(s<95))),iterations=4); m=nd.binary_closing(m,iterations=6)&nd.binary_dilation(r,iterations=5); tx=a[...,:3]-nd.gaussian_filter(a[...,:3],(5,5,0)); a=preenche(a,m); t=np.roll(tx,170,0); a[m,:3]+=.8*np.where(np.abs(t[m]).max(-1,keepdims=True)<40,t[m],0)
    RO=W/'ROCKEB.TTF' if (W/'ROCKEB.TTF').exists() else W/'ariblk.ttf'; e=np.array([.68,-.733]); M=np.zeros(a.shape[:2])
    for t,x,y,l,c in(('Soba',152,252,100,34),('Gelado',152,322,140,29),('$6.80',178,388,98,25)): M=np.maximum(M,linha(a.shape,t,RO,(x,y),(x+e[0]*l,y+e[1]*l),c,perp=None))
    logo(a,M,(252,246,236),[(6,1,(18,12,10))]); sg(n,a)
    n='chr210_h_nuki_nomip_eng'; a=carrega(n); a[...,:3]=(29,60,110); a[...,3]=0; M=np.zeros(a.shape[:2]); f=ImageFont.truetype(str(RO),200); T='SOBA DO TRIGO'; adv=[f.getlength(c) for c in T]; tot=sum(adv); R_=152; C=(32,250); a0,a1=np.deg2rad(20),np.deg2rad(162); k=(a1-a0)*(R_+11)/tot; u=0
    for c,w in zip(T,adv):
        th=a0+(u+w/2)/tot*(a1-a0); u+=w
        if c==' ': continue
        P_=np.array([C[0]+R_*np.sin(th),C[1]-R_*np.cos(th)]); e=np.array([np.cos(th),np.sin(th)]); M=np.maximum(M,linha(a.shape,c,RO,P_-e*w*k*.46,P_+e*w*k*.46,23))
    letras(a,M,(190,208,232),[(5,1,(40,82,146))]); sg(n,a)
def comite():
    n='gs6_chr214_pl_bm_nomip_eng'; a=carrega(n); CR=W/'arial.ttf'
    for b,t,x,len_,lim in(((40,145,98,490),'Pol Ítico',90,236,None),((168,145,226,490),'Abraão Ítico',219,318,None),((412,240,470,490),'Pol Ítico',463,236,240)):
        r=caixa(a.shape,b); m=nd.binary_dilation(r&(lum(a)>(118 if lim is None else 150)),iterations=2); a=preenche(a,m); M=linha(a.shape,t,CR,(x,318+len_/2),(x,318-len_/2),38,traco=.03)
        if lim: M[:lim]=0
        cola(a,M,(250,250,250))
    sg(n,a)
    def daruma(a,pol,t,q,k):
        r=poli(a.shape,pol); m=nd.binary_dilation(r&((a[...,0]<120)|(a[...,1]>95)),iterations=2)&nd.binary_dilation(r,iterations=2); m=nd.binary_closing(m,iterations=3); a[...,:3]=preenche(a,m)[...,:3]; M=quad(a.shape,flat(t,W/'segoeprb.ttf' if 0 else W/'BRUSHSCI.TTF' if 0 else W/'ariblk.ttf')[0],q); logo(a,M,(22,18,18),[(k,1,(250,246,244))]); return a
    n='chr226_body_bm_nomip_eng'; a=carrega(n)
    daruma(a,[(598,675),(785,668),(790,715),(765,732),(640,735),(605,715)],'ÍTICO',[(620,672),(772,668),(764,720),(628,726)],4); daruma(a,[(318,614),(392,614),(388,644),(322,644)],'PI',[(332,616),(380,616),(378,641),(330,641)],2.5); daruma(a,[(212,294),(256,294),(252,314),(216,314)],'PI',[(219,296),(249,296),(247,312),(219,312)],2); sg(n,a)
    n='chr226_face_bm_nomip_eng'; a=carrega(n); r=caixa(a.shape,(50,518,508,592)); m=nd.binary_dilation(r&(a[...,:3].max(-1)-a[...,:3].min(-1)>25),iterations=3); a=preenche(a,m); M=quad(a.shape,flat('POL ÍTICO',AB,.03)[0],[(100,520),(462,520),(462,582),(100,582)]); logo(a,M,(250,48,62),[(5,1,(52,92,160))]); sg(n,a)
    n='chr227_kago_bm_nomip_eng'; a=carrega(n); a=daruma(a,[(232,775),(495,765),(490,815),(450,850),(280,850),(240,815)],'ÍTICO',[(275,770),(460,766),(450,838),(285,842)],5)
    r=caixa(a.shape,(740,200,1338,410)); L=lum(a); m=nd.binary_dilation(r&((L<45)|(L>150)),iterations=4); m&=caixa(a.shape,(735,196,1342,420)); a=preenche(a,m); M=poe(a.shape,'Pol Ítico',AB,775,1305,352,112,alin='c',traco=.03); logo(a,M,(222,226,234),[(17,2,(14,16,26))])
    r=caixa(a.shape,(745,568,1328,850)); a[568:632,745:1328,:3]=np.median(a[568:632,735:742,:3],(0,1)); a[632:850,745:1328,:3]=(254,254,254); M=quad(a.shape,flat('RESGATE',IM)[0],[(775,580),(1322,580),(1298,784),(755,784)]); logo(a,M,(10,8,10),[(5,1,(255,255,255))])
    esc(a,'A GLÓRIA DE KURAIN',765,848,1312,848,42,W/'times.ttf',(12,10,12),cheio=True,traco=.01); sg(n,a)
if __name__=='__main__': globals()[sys.argv[1]]()
