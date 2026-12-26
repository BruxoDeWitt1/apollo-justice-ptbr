# AA5: camisetas do aquario, cordao RIMAS, livro da Ordem, bone, quadro dos creditos, papel de parede do titulo
from fundo7 import *
from poster5 import g_
import sys
AR=W/'arialbd.ttf'
def camisa(n):
    a=en(n); sh=a.shape; r=caixa(sh,(592,257,872,304)); tx=lambda q:(np.abs(lum(q)-nd.median_filter(lum(q),(1,1)))>0)|True
    o=a.copy(); esc_=r&((lum(a)<85)|(a[...,:3].min(-1)>150)); t=nd.binary_dilation(esc_,iterations=4)&r&~caixa(sh,(700,250,745,260)); y=np.arange(sh[0])
    # tecido liso: interpola na vertical, coluna a coluna, entre acima e abaixo da faixa
    y0,y1=257,303; k=((np.arange(y0,y1)-y0)/(y1-y0))[:,None,None]; A=nd.gaussian_filter1d(a[y0-3:y0,:,:3].mean(0),1,axis=0); B=nd.gaussian_filter1d(a[y1:y1+3,:,:3].mean(0),1,axis=0); dif=(np.abs(A-B).max(-1)>14)|((np.arange(sh[1])>686)&(np.arange(sh[1])<786)); A[dif]=B[dif]; F_=A[None]*(1-k)+B[None]*k; al=nd.gaussian_filter(t.astype(float),1)[y0:y1,:,None]; a[y0:y1,:,:3]=a[y0:y1,:,:3]*(1-al)+F_*al; g_(a,(560,230,900,320))
    M=linha(sh,'Aquário Vento em Popa',AR,(602,286),(862,286),16.5,esp=.02,traco=.02); cola(a,nd.gaussian_filter(borda(M,3.6),.7),(206,218,238)); cola(a,M,(10,12,18)); sal(n,a)
def cami1(): camisa('gs5_chr223_head_leg_bm_nomip')
def cami2(): camisa('gs5_chr224_hat_leg_bm_nomip')
def placa():
    n='gs5_chr224_moji_mark_bm_nomip'; a=en(n); sh=a.shape; r=caixa(sh,(120,676,880,976)); y=slice(676,976); base_=np.stack([np.interp(np.arange(sh[1]),[100,900],[np.median(a[y,95:112,c]),np.median(a[y,885:902,c])]) for c in range(3)],-1); k=nd.gaussian_filter(r.astype(float),2)[...,None]*r[...,None]; a[...,:3]=a[...,:3]*(1-k)+base_[None]*k; g_(a,(100,660,900,985)); M=np.zeros(sh[:2])
    for A,b,x0,y0,c1,c2 in (('A','quário',200,818,124,96),('V','ento em Popa',105,950,116,80)):
        from itens5 import larg
        w=larg(A,AR,c1); M=np.maximum(M,linha(sh,A,AR,(x0,y0),(x0+w,y0),c1,traco=.01)); w2=larg(b,AR,c2,.0)*(.94 if b[0]=='e' else 1); x=x0+w-(10 if A=='V' else 2); M=np.maximum(M,linha(sh,b,AR,(x,y0),(x+w2,y0),c2,traco=.01))
    cola(a,nd.gaussian_filter(borda(M,14),1),(250,250,255)); cola(a,M,(6,8,8)); sal(n,a)
def rimas():
    n='gs5_chr224_neck_body_bm_nomip'; a=en(n); sh=a.shape; o=a.copy(); z=8; Y0,X0=496,916
    J=(slice(496,632),slice(916,970)); up=lambda q:cv2.resize(q.astype(np.float32),None,fx=z,fy=z,interpolation=cv2.INTER_CUBIC); q=up(o[J][...,:3]); H,Wd=q.shape[:2]; P=lambda L:poli((H,Wd,4),[((x-X0)*z,(y-Y0)*z) for x,y in L])
    fora=[(935,501),(950,501),(963,517),(963,524),(960.5,532),(960.5,549),(960.5,564),(963,571),(961.5,580),(961.5,626),(922,626),(922,517)]
    b1=[(938.5,517),(946.5,517),(946.5,549),(938.5,549)]; b2=[(938.5,565),(946.5,565),(946.5,627),(938.5,627)]
    dom=P([(921,500.2),(957,500.2),(966,503),(964,512),(963,530),(962,548),(966,566),(962.6,572),(962.6,612),(966,628),(921,627.6)]); A_=P(fora)&~P(b1)&~P(b2)
    y=np.arange(H)/z+Y0; px=lambda x0,x1:np.stack([np.interp(np.arange(496,632)+0.,np.arange(496,632)+0.,o[496:632,x0:x1,c].mean(1)) for c in range(3)],-1)
    est=np.stack([np.interp(y,np.arange(496,632),px(928,936)[:,c]) for c in range(3)],-1); fun=np.stack([np.interp(y,[500,640],[205,205]) for _ in range(1)],-1)
    N=q.copy(); fundo_=np.median(o[522:545,944:958,:3].reshape(-1,3),0); N[dom]=fundo_; N=np.where((dom&A_)[...,None],est[:,None]*np.array(1.),N)
    d=nd.distance_transform_edt(~A_)/z; di=nd.distance_transform_edt(A_)/z; lin=(d<1.5)&~A_&dom; N[lin]=(22,12,4)
    # biseis claros no topo das travessas de baixo e fio claro na borda esquerda
    for y0,x0,x1,h in ((549,938,960.5,4),): N[P([(x0,y0),(x1,y0),(x1,y0+h),(x0,y0+h)])&A_]=(253,236,140)
    lado=A_&(di<1.8)&~nd.shift(A_,(0,int(1.8*z)),order=0,cval=0); N[lado]=N[lado]*.5+np.array((252,214,60))*.5
    est_=P([(921,523),(938,523),(938,628),(921,628)]); N[est_]=q[est_]; N=cv2.GaussianBlur(N,(0,0),z*.42); N=cv2.resize(N,(54,136),interpolation=cv2.INTER_AREA); k=cv2.resize(cv2.GaussianBlur((dom&~est_).astype(np.float32),(0,0),z*.35),(54,136),interpolation=cv2.INTER_AREA)[...,None]; a[J][...,:3]=0; a[J]=np.dstack([o[J][...,:3]*(1-k)+N*k,o[J][...,3]]); sal(n,a)
def livro():
    n='gs5_chr214_neck_hair_bm_nomip'; a=en(n); sh=a.shape; r=np.zeros(sh[:2],bool)
    for b in ((604,683,660,712),(514,724,658,868),(371,864,585,934)): r|=caixa(sh,b)
    num=caixa(sh,(518,838,540,868)); t=nd.binary_dilation(r&(a[...,0]>125)&(a[...,1]>85),iterations=3)&r&~num; cor=np.median(a[r&(a[...,0]>170)&(a[...,1]>120)][:,:3],0); preenche(a,t); g_(a,(365,660,680,950)); F_=W/'timesbd.ttf'; F_=W/'CENTURY.TTF'; M=np.zeros(sh[:2])
    for tx,x0,x1,y,c in (('Edição',611,656,706,16),('Dir. Civil',525,614,750,20),('Dir. Empresarial',517,656,788,19),('Dir. Penal',517,628,826,20),('ª',543,551,864,20),('de',601,619,864,19),('O Zen e a Arte de Passar',379,578,895,19),('na Prova da Ordem',386,553,926,19)): M=np.maximum(M,linha(sh,tx,F_,(x0,y),(x1,y),c,traco=.02))
    cola(a,M*.97,cor); sal(n,a)
def bone():
    n='image04_01'; a=en(n); sh=a.shape; v=lambda x,y:(x/5+170,y/5+60); w=lambda x,y:(x/1.7057+150,y/1.7057); z=4; Y,X=slice(56,185),slice(165,505); g=lambda L:nd.zoom(poli(((Y.stop-Y.start)*z,(X.stop-X.start)*z,4),[((v(*p)[0]-X.start)*z,(v(*p)[1]-Y.start)*z) for p in L]).astype(float),1/z,order=1)
    def G(L): m=np.zeros(sh[:2]); k=g(L); m[Y,X]=nd.gaussian_filter(k,.35); return m
    aba=[(95,474),(200,436),(300,409),(400,389),(460,378),(560,366),(680,362),(780,369),(870,386),(960,406),(1060,426),(1150,449),(1250,474),(1350,504),(1450,526),(1560,558),(1640,584)]
    painel=G(aba+[(1640,0),(603,0),(520,40),(430,95),(340,160),(262,232),(190,296),(140,366),(98,440)]); esq=G([(596,0),(460,385),(60,520),(60,0)])[...,None]; cor=np.array((169,209,233.))*(1-esq)+np.array((222,236,246.))*esq
    lt=painel*nd.gaussian_filter(nd.binary_dilation((lum(a)<185)|(np.abs(a[...,:3]-cor).max(-1)>16),iterations=2).astype(float),.5); lt=np.minimum(lt,painel)[...,None]; a[...,:3]=a[...,:3]*(1-lt)+cor*lt; g_(a,(150,0,650,220))
    M=emquad(sh,'Aquário',AR,[w(222,112),w(548,104),w(545,178),w(208,194)],traco=.01); M=np.maximum(M,emquad(sh,'Vento em Popa',AR,[w(66,252),w(560,194),w(556,284),w(40,335)],traco=.01)); M*=painel; lz=np.array((9,9,14.))*(1-esq)+np.array((52,108,166.))*esq; m=M[...,None]; a[...,:3]=a[...,:3]*(1-m)+lz*m
    fio=G([(x,y-3) for x,y in aba]+[(x,y+13) for x,y in aba[::-1]])*nd.gaussian_filter(caixa(sh,(250,120,470,170)).astype(float),2); fio=fio[...,None]; a[...,:3]=a[...,:3]*(1-fio)+np.array((9,36,94.))*fio; sal(n,a)
def quadro():
    n='credit_image13'; a=en(n); sh=a.shape; o=a.copy(); V=np.stack([lg(n,l)[...,:3] for l in ('fr','de','zhcn','ko')]); ix=np.argsort(np.stack([nd.maximum_filter(q,5) for q in V.sum(-1)]),0)[0]; F_=np.take_along_axis(V,ix[None,...,None],0)[0]; F_[280:440,300:880]=np.stack([nd.median_filter(F_[280:440,300:880,c],19) for c in range(3)],-1); J=caixa(sh,(262,60,905,560)); F_=nd.gaussian_filter(F_,(2,2,0)); par=pol(a,[(690,560),(760,460),(870,390),(905,390),(905,560)])|pol(a,[(505,500),(600,560),(500,560)]); k=nd.gaussian_filter((J&~nd.binary_dilation(par,iterations=6)).astype(float),3)[...,None]; a[...,:3]=a[...,:3]*(1-k)+F_*k; g_(a,(200,40,1100,560))
    R=[('l',0,0,0,10),('l',-.6,.2,4.4,.9),('l',4.4,.9,3.9,8.6),('l',4,9.3,-.2,10)],[('l',0,3.6,.3,10),('l',0,3.7,3.4,3.3),('l',3.4,3.3,3.5,6.6),('l',3.6,6.5,.2,7),('l',.2,9.6,3.8,9.3)],[('l',0,3.6,.2,10),('l',0,4,3.2,3.4),('l',3.1,3.5,3.2,9.8),('l',3.2,3.9,6.3,3.3),('l',6.2,3.4,6.1,10)],[('l',0,3.6,-.1,10),('l',0,.6,0,1.9)],[('l',3.6,3.4,.2,4),('l',.3,4,.4,6.4),('l',.3,6.6,3.6,6.3),('l',3.6,6.3,3.4,9.4),('l',3.5,9.3,0,10)],[('l',3.4,3.3,.2,3.9),('l',.3,4,.2,6.5),('l',.2,6.7,3.5,6.4),('l',3.5,6.4,3.4,9.5),('l',3.5,9.4,-.2,9.9)],[('l',.2,3.9,3.4,3.4),('l',3.4,3.3,3.6,10),('l',3.5,6.4,.1,6.9),('l',.1,6.8,.2,9.8),('l',.1,9.8,3.6,9.4),('l',0,1.6,1.2,.7),('l',1.2,.7,2.3,1.5),('l',2.3,1.5,3.6,.6)],[('l',0,3.8,.1,9.9),('l',0,3.8,3.7,3.4),('l',3.7,3.3,3.6,9.7),('l',3.7,9.6,0,10)]
    M=np.zeros((sh[0]*2,sh[1]*2)); x=300; u=9.2; W_=[4.6,3.8,6.4,.5,3.8,3.8,3.8,4.0]
    for ls,wd in zip(R,W_):
        for _,x0,y0,x1,y1 in ls:
            P=np.array([[x+x0*u,258+y0*u],[x+x1*u,258+y1*u]]); d=P[1]-P[0]; d/=np.hypot(*d); e=np.array([-d[1],d[0]])*4.6; f=d*1.5; M=np.maximum(M,poli(M.shape+(4,),[tuple(2*q) for q in (P[0]-e-f,P[0]+e-f,P[1]+e*.9+f,P[1]-e*.9+f)]).astype(float))
        x+=wd*u+24
    M=nd.gaussian_filter(M,1)[::2,::2]; rng=np.random.RandomState(5); gr=nd.gaussian_filter(rng.rand(*sh[:2]),1); M*=np.clip(1+(gr-.5)*1.2,.75,1); ink=caixa(sh,(290,250,880,355))&(lum(o)-lum(a)>30); xs=np.nonzero(ink)[1]; c=np.stack([np.poly1d(np.polyfit(xs,o[ink][:,i],1))(np.arange(sh[1])) for i in range(3)],-1); m=M[...,None]*.95; a[...,:3]=a[...,:3]*(1-m)+c[None]*m; sal(n,a)
def cartela():
    F1='gs5_bg0302_01_bm_nomip'
    for n in ('ios_title_wallpaper03',):
        d=en(n); o,c=en(F1),ab(F1)
        for cs,cd,e in (((520,630,1120,800),(1255,0,1680,140),np.arange(.54,.70,.01)),((512,848,862,966),(1340,130,1590,222),np.arange(.5,.75,.01))):
            H=acha(o,d,cs,cd,e,'aspecto'); k=np.zeros(o.shape[:2],bool); k[cs[1]:cs[3],cs[0]:cs[2]]=1; kk=k[...,None]; d=cobre(d,np.where(kk,o,0),np.where(kk,c,0),H,box=cs,oc_=False,folga=2)
        salva(nm(n),d)
D={'1':cami1,'2':cami2,'3':placa,'4':rimas,'5':livro,'6':bone,'7':quadro,'8':cartela}
if __name__=='__main__': D[sys.argv[1]]()
