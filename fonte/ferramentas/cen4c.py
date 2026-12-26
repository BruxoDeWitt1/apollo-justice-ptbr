# AA4: quadros (jornal, letra da musica, selo, fitas, ficha medica, foto, placa)
from cartas4 import *
from PIL import Image,ImageDraw
SEU='../fontes/fot-seuratpron-m.otf'; TB=W/'timesbd.ttf'; TR=W/'times.ttf'
def restos(a,reg,k=31,d=14,sup=None):
    """apaga sobras escuras (letras comuns a todas as linguas) numa superficie clara"""
    R=regiao(a.shape,reg); y,x=np.nonzero(R); J=np.s_[max(0,y.min()-40):y.max()+41,max(0,x.min()-40):x.max()+41]; b=a[J]; l=lum(b); f=nd.gaussian_filter(nd.grey_closing(nd.median_filter(l,5),(k,k)),2); m=nd.binary_dilation((f-l>d)&R[J],iterations=3)&R[J]; f3=np.stack([nd.gaussian_filter(nd.grey_closing(b[...,c],(k,k)),2) for c in range(3)],-1); b[m,:3]=f3[m]
def f72():
    o=en('bg_evt72'); a=en('bg_evt72'); H=sift(en('bg_evt33'),o); reg=[(560,70),(1545,330),(1320,1010),(490,900)]; R=regiao(a.shape,reg)
    escuro(a,'bg_evt72',reg,claro=False); ch=nd.binary_dilation(np.abs(a-o)[...,:3].max(-1)>5,iterations=2); m=nd.median_filter(a[...,:3],(7,7,1)); a[ch,:3]=m[ch]; guarda(a)
    M=cv2.warpPerspective(mascara('33').astype(np.float32),H,(a.shape[1],a.shape[0]),flags=cv2.INTER_AREA); cola(a,M*.97,(60,79,101)); sal('bg_evt72',a)
def tegami():
    o72=en('bg_evt72'); H1=sift(en('bg_evt33'),o72); M0=mascara('33'); d0=en('tegami0'); g=lambda v:np.clip((v-v.min())/(np.percentile(v,99)-v.min())*255,0,255)
    f=np.repeat(g(lum(o72))[...,None],4,2); f[...,3]=255; t=np.repeat(g(lum(d0))[...,None],4,2); t[...,3]=255; H2=sift(f,t); print(H2.round(3).tolist()); H=H2@H1
    for i in range(3):
        n=f'tegami{i}'; a=en(n); o=a.copy(); sh=a.shape; R=regiao(sh,[(0,0),(330,0),(330,150),(0,170)]); escuro(a,n,(0,0,330,170),claro=False); b=nd.median_filter(a[...,:3],(9,9,1)); ch=nd.binary_dilation((lum(o)<70)&R,iterations=4); a[ch,:3]=b[ch]; guarda(a)
        M=cv2.warpPerspective(M0.astype(np.float32),H,(sh[1],sh[0]),flags=cv2.INTER_AREA); cola(a,M*.97,np.median(o[(lum(o)<30)&R][:,:3],0)); sal(n,a)
def f21():
    n='bg_evt21'; o=en(n); a=en(n); sh=a.shape; reg=(140,250,1420,1035); escuro(a,n,reg,claro=False)
    for (x0,y0,x1,y1) in((1190,215,1420,310),(1190,790,1420,900),(720,410,1000,480),(290,790,430,920)): a[y0:y1,x0:x1]=o[y0:y1,x0:x1]
    ch=nd.binary_dilation(np.abs(a-o)[...,:3].max(-1)>4,iterations=3)&(lum(a)>150)&caixa(sh,(140,250,1420,975)); pap=np.median(a[300:1000,300:1300:7,:3].reshape(-1,3),0); a[ch,:3]=np.median(a[300:1000,300:1300:7,:3].reshape(-1,3),0)
    for x0,y0,x1,y1 in ((145,325,240,378),(145,376,200,394),(194,370,245,386),(906,418,1070,468),(640,620,720,720)): a[y0:y1,x0:x1,:3]=pap
    vm=nd.binary_dilation((a[...,0]-a[...,2]>25)&caixa(sh,(200,940,1200,1050)),iterations=3); a[vm,:3]=pap
    guarda(a); K=(35,33,33); C=lambda t,O,X,h,f,cor,**k:cola(a,linha(sh,t,f,O,X,h,**k),cor)
    C('Prontuário Médico',(540,303),(1010,303),40,TB,K); C('N.º',(153,386),(205,383),34,W/'arial.ttf',K); C('ID',(174,473),(212,470),32,TR,K,traco=.01)
    C('Nome do paciente',(173,551),(455,525),32,TR,K,traco=.01); C('Médico',(912,457),(1013,457),32,TB,K); C('Enfermeira',(912,640),(1065,640),32,TB,K); C('IDADE',(176,832),(268,825),27,TB,K); C('ALTURA',(470,817),(597,817),27,TB,K); C('PESO',(793,817),(880,817),27,TB,K)
    for t,O,X,h in [('Lóki Kitaki',(242,701),(660,693),68),('Errasmo Médici',(942,560),(1368,562),50),('Alita Noivaes',(942,743),(1290,745),50)]: C(t,O,X,h,SP,(58,61,63),traco=.006)
    C('Bala alojada perto do coração.',(238,1012),(1060,1003),54,SP,(205,20,24),traco=.012); sal(n,a)
def f2d():
    n='bg_evt2d'; o=en(n); a=en(n); sh=a.shape
    for reg in((190,100,1960,428),(140,480,750,610)):
        cor=np.median(o[(lum(o)<90)&caixa(sh,reg)][:,:3],0); escuro(a,n,reg,claro=False); ch=nd.binary_dilation(np.abs(a-o)[...,:3].max(-1)>8,iterations=2)&caixa(sh,reg); m=nd.median_filter(a[...,:3],(9,9,1)); a[ch,:3]=m[ch]; restos(a,reg,61,22); print(cor)
    guarda(a); cor=(84,76,70)
    for t,x0,x1,y,h,e in [('Síndrome de Incuritis',235,1880,243,108,.06),('Primeiro Caso no País',235,1880,386,108,.06),('A doença nunca esteve',165,720,532,34,.04),('tão perto de nós',240,645,585,34,.04)]: cola(a,linha(sh,t,TR,(x0,y),(x1,y),h,e,.016)*.95,cor)
    sal(n,a)
def f62():
    n='bg_evt62'; o=en(n); a=en(n); sh=a.shape; R=[(150,105,1560,243),(350,300,1500,1080),(2100,300,2620,420),(2100,470,3230,860),(2100,890,3040,1075)]
    for r in R: escuro(a,n,r,claro=False)
    ch=nd.binary_dilation(np.abs(a-o)[...,:3].max(-1)>6,iterations=2); m=nd.median_filter(a[...,:3],(9,9,1)); a[ch,:3]=m[ch]; guarda(a); Y=[376.6,461.8,550,640,782,867,954.6,1044]
    L=list(zip(['Doçura,  doçura...','Naquela noite, em teus braços.','Quando roubaste as chaves','que o meu coração guardava.','Prazer,  prazer...','Fugaz melodia','Que me envolve assim,','E agora pelo ar eu vou.'],[376]*8,Y))+[('Oh...  Oh...',2120,388)]+list(zip(['Arde em meu coração. Fogo.','Queima o meu amor. Todo o amor.','Como uma bala de amor. Fogo.','Leva a minha vida. Toda a vida.'],[2124]*4,[535,623.5,710.6,800]))+[('Guitarra, guitarra...',2118,960),('Juntos rumo ao céu.',2118,1049)]
    M=np.zeros(sh[:2])
    for t,x,y in L: M=np.maximum(M,escr(sh,t,(x,y),0,55,k=.86,cis=.17,fonte=SEU,traco=.02,lim=1060))
    cola(a,M,(82,54,48)); T=escr(sh,'A Serenata da Guitarra',(175,234),0,108,k=.80,cis=.2,fonte=SEU,traco=.02,lim=1375)
    s=nd.gaussian_filter(np.roll(T,(7,7),(0,1)),4)*.45; cola(a,s,(120,60,40)); cola(a,T,(139,33,25)); sal(n,a)
def f35(n='bg_evt35',pr=True):
    o=en(n); a=en(n); sh=a.shape; reg=(708,1008,1140,1064); maioria(a,n,reg); y0,y1,x0,x1=1016,1055,715,1130; a[y0:y1,x0:x1,:3]=nd.median_filter(a[...,:3],(7,7,1))[y0:y1,x0:x1]; guarda(a); T=linha(sh,'TRUPE GRAMARYE',W/'CANDARAB.TTF',(721,1048),(1079,1048),29,.03); B=np.clip(cv2.dilate(T.astype(np.float32),cv2.getStructuringElement(2,(7,7))),0,1); B=nd.gaussian_filter(B,.8); cola(a,B,(14,12,14)); cola(a,T,(200,200,200)); sal(n,a)
def f2a():
    n='bg_evt2a'; o=en(n); a=en(n); sh=a.shape; v=lambda x,y:(900+1.2077*x,500+1.2077*(y-798))
    reg=[v(*p) for p in [(38,1165),(60,1200),(100,1235),(120,1210),(395,1022),(335,1438),(410,1440),(500,885),(430,868),(425,905)]]; escuro(a,n,reg,claro=False); R=regiao(sh,reg); ch=nd.binary_dilation(np.abs(a-o)[...,:3].max(-1)>5,iterations=2)&R; m=nd.median_filter(a[...,:3],(7,7,1)); a[ch,:3]=m[ch]; restos(a,[v(*p) for p in [(55,1165),(103,1212),(404,986),(419,915)]],45,9); restos(a,[v(*p) for p in [(441,890),(490,893),(404,1436),(353,1432)]],45,9); 
    for y in range(650,745):
        xe=1420-(y-644)*22/101; J=np.s_[y,int(xe-26):int(xe)+1,:3]; a[J]=np.where(a[J].mean(-1,keepdims=True)<222,229,a[J])
    q=np.s_[655:740,1375:1418]; w=regiao(sh,[(1386,655),(1416,655),(1396,742),(1376,742)])*1.; w=nd.gaussian_filter(w,3)[q][...,None]; a[q][...,:3]=a[q][...,:3]*(1-w)+nd.gaussian_filter(a[...,:3],(4,4,0))[q]*w
    I=Image.new('L',(2176*2,1280*2)); ImageDraw.Draw(I).line([(2840,1288),(2746,1792)],fill=255,width=4); cola(a,np.array(I.resize((2176,1280),Image.LANCZOS))/255*.75,(125,125,125))
    f=nd.gaussian_filter1d(a[590:640,1430:1488,:3],7,axis=0); w=np.exp(-((np.arange(590,640)-612)/9.)**2)[:,None,None]; a[590:640,1430:1488,:3]=a[590:640,1430:1488,:3]*(1-w)+f*w; guarda(a)
    F=W/'arial.ttf'; A,B=v(92,1212),v(417,983); M=linha(sh,'EMBALADO A VÁCUO',F,A,B,50,.02,.02)
    A,B=np.array(v(430,1340)),np.array(v(490,905)); M2=linha(sh,'NÃO ABRIR',F,tuple(A),tuple(B),52,.05,.02); e=(B-A); gap=.17
    M2=np.maximum(M2,linha(sh,'NÃO ABRIR',F,tuple(A-e*(1+gap)),tuple(B-e*(1+gap)),52,.05,.02)); f2=regiao(sh,[v(*p) for p in [(425,868),(505,885),(414,1445),(335,1440)]]); M=np.where(f2,0,M)
    cola(a,np.maximum(M,M2*f2)*.9,np.median(o[(lum(o)<165)&(lum(o)>125)&regiao(sh,[v(*p) for p in [(60,1165),(100,1212),(380,1010),(350,960)]])][:,:3],0)); sal(n,a)
def f67(n):
    o=en(n); a=en(n); sh=a.shape; reg=(520,872,1160,955); c=(lum(o)>200)&caixa(sh,reg); cor=np.median(o[nd.binary_erosion(c)][:,:3],0); x=o[880:948,470:520,:3]; m=np.median(x.reshape(-1,3),0); print(cor,m)
    J=np.s_[874:955,520:1160]; a[J+(np.s_[:3],)]=np.median(o[874:955,470:520,:3],1)[:,None]*.5+np.median(o[874:955,1165:1195,:3],1)[:,None]*.5; guarda(a); T=linha(sh,'NÃO ABRIR',SEU,(585,949),(1095,949),53,.06,.035); s=nd.gaussian_filter(np.roll(T,(2,2),(0,1)),2)*.35; cola(a,s,m*.75); cola(a,T,cor); sal(n,a)
def f1b():
    n='bg_evt1b'; o=en(n); a=en(n); sh=a.shape; k=280/1200*2.07; v=lambda x,y:(1380+x*k,120+(y-1445)*k)
    r1=[v(*p) for p in [(150,1690),(155,1738),(512,1583),(500,1516)]]; r2=[v(*p) for p in [(186,1758),(200,1852),(398,1772),(376,1676)]]; L=lum(o)
    for r in(r1,r2):
        R=regiao(sh,r); D=nd.grey_opening(L,(9,9)) if r is r1 else nd.grey_closing(L,(11,11)); D=nd.gaussian_filter(D,3); w=nd.gaussian_filter(R*1.,1.2)[...,None]; a[...,:3]=a[...,:3]*(1-w)+D[...,None]*w
    guarda(a); T=linha(sh,'Clínica Médici',TB,v(165,1733),v(505,1583),19,0,.01); T=nd.gaussian_filter(T,1.0); a[...,:3]=a[...,:3]*(1-T[...,None])+T[...,None]*np.clip(nd.gaussian_filter(L,25)[...,None]*1.75,110,185)
    U=np.maximum(linha(sh,'Faça já sua',TB,v(196,1796),v(372,1720),13),linha(sh,'consulta!',TB,v(203,1840),v(385,1761),13)); U=nd.gaussian_filter(U,1.1); a[...,:3]*=1-U[...,None]*.7; sal(n,a)
def f29():
    n='bg_evt29'; a=en(n); sh=a.shape; reg=(985,955,1720,1040); o=en(n); L=[lg(n,l) for l in('en','fr','de')]; bg=a.copy(); escuro(bg,n,reg,claro=True); bs=np.min([lum(v) for v in L],0)
    J=np.s_[955:1040,900:1720]; al=lambda v:np.clip((lum(v)[J]-bs[J]-20)/(235-bs[J]),0,1)
    F,D=al(L[1]),al(L[2]); F[F<.12]=0; D[D<.12]=0; T=np.zeros((85,820)); x=[122]
    def g(X,x0,x1,z=1.):
        v=X[:,x0:x1].copy(); lb,k=nd.label(v>.3); sz=nd.sum(v>.3,lb,range(1,k+1)); 
        for q in range(k):
            if sz[q]<40: v[nd.binary_dilation(lb==q+1,iterations=2)&(lb!=np.argmax(sz)+1)]=0
        if z!=1: h=int(round(85*z)); w=int(round(v.shape[1]*z)); V=np.array(Image.fromarray((v*255).astype('uint8')).resize((w,h),Image.LANCZOS))/255.; b=int(round(56*z)); v=V[b-62:b-62+85]
        w=v.shape[1]; T[:,x[0]:x[0]+w]=np.maximum(T[:,x[0]:x[0]+w],v); x[0]+=w
    P,A_,I_,S_=(F,135,249),(F,248,284),(F,641,664),(F,613,642)
    for q in (P,A_,I_,S_,A_,(F,379,416),(F,414,445),(D,338,375,1.2),(F,445,474),None,(F,497,571),(F,573,613),S_,I_,(F,664,692),A_,I_,S_):
        if q is None: x[0]+=20
        else: g(*q)
    print('fim',x)
    b=bg[J]; z=nd.binary_dilation((lum(b)>125)&(np.arange(85)[:,None]>30),iterations=3); v=(~z)*1.; wz=nd.gaussian_filter(v,(3,6)); b0=np.stack([nd.gaussian_filter(b[...,c]*v,(3,6))/np.maximum(wz,1e-6) for c in range(3)],-1); b[z,:3]=b0[z]; yy=np.clip((np.arange(85)-8)/12,0,1)*np.clip((83-np.arange(85))/8,0,1); m=nd.gaussian_filter(nd.median_filter(b[...,:3],(9,15,1)),(2,4,0)); w=(yy[:,None]*np.clip((np.arange(820)-70)/20,0,1))[...,None]; b[...,:3]=b[...,:3]*(1-w)+m*w
    a[J]=b; guarda(a); G=np.clip(nd.gaussian_filter(np.maximum.accumulate(nd.maximum_filter(T,5)[None])[0],5)*1.3,0,.85)[...,None]; b[...,:3]=b[...,:3]*(1-G)+np.array([42,26,92])*G; b[...,:3]=b[...,:3]*(1-T[...,None])+np.array([255,253,250])*T[...,None]; a[J]=b; sal(n,a)
def f56():
    n='bg_evt56'; o=en(n); a=en(n); H=sift(en('bg0028'),o,(1200,400,2170,1000)); T=ab('bg0028'); a=cobre(o,en('bg0028'),T,H); guarda(o); sal(n,a)
if __name__=='__main__':
    k=sys.argv[1]; {'67':lambda:f67('bg_evt67'),'68':lambda:f67('bg_evt68')}.get(k,globals().get('f'+k) or globals().get(k))()
