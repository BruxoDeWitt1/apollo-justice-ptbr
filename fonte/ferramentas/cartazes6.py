# AA6: cartazes e logotipos (fundo reconstruido com as outras linguas; letras novas com contornos e brilho)
from fundo6 import *
from ver import acha
def nm(n): return acha(n).stem
def base(n): return n.split('__')[-1].replace('.en','')
def en(n): return abre(nm(n))
def limpo(n,reg,tinta,dil,langs=None,a=None,cons=None):
    """troca reg pelo fundo: em cada pixel usa as linguas sem tinta ali; onde todas tem tinta, preenche"""
    N=nm(n); a=abre(N) if a is None else a; y,x=np.nonzero(reg); J=(slice(max(0,y.min()-20),y.max()+21),slice(max(0,x.min()-20),x.max()+21)); ls,A=pilha(base(N)); K=nd.generate_binary_structure(2,1)
    I=[i for i,l in enumerate(ls) if not langs or l in langs]; V=np.stack([A[i][J].astype(float) for i in I]); T=np.stack([nd.binary_dilation(tinta(v),K,dil) for v in V]); r=reg[J]
    W_=(~T).astype(float); s=W_.sum(0); V2=np.where(T[...,None],np.nan,V); 
    with np.errstate(all='ignore'):
        import warnings; warnings.simplefilter('ignore'); med=np.nanmedian(V2,0)
    q=a[J].copy(); k=r&(s>0); q[k]=med[k]
    U=[j for j,i in enumerate(I) if ls[i]!='de']; o=np.zeros(r.shape,bool)
    if cons is not None and len(U)>=4:
        X=V[U]; D=np.abs(X[:,None]-X[None]).max(-1); ac=(D<30).sum(1); b=(ac*10000-D.sum(1)).argmax(0); vv=np.take_along_axis(X,b[None,...,None],0)[0]; o=r&(s==0)&(np.take_along_axis(ac,b[None],0)[0]>=3); o=nd.binary_opening(o&cons[J]); q[o]=vv[o]
    q=preenche(q,r&(s==0)&~o); so=nd.gaussian_filter(r.astype(float),1.2)[...,None]; a=a.copy(); a[J]=np.where(r[...,None],q,a[J]); return a
def flat(t,fonte,traco=0,tam=300,esp=0):
    m,x0,b,cap,w=texto(t,fonte,esp,traco,tam); bb=m.getbbox(); return m.crop(bb),b-bb[1],cap
def envelope(sh,m,xs,top,bot,n=3):
    """texto plano esticado entre as curvas top(x) e bot(x)"""
    w,h=m.size; from scipy.interpolate import PchipInterpolator as PI; ft=PI(xs,top); fb=PI(xs,bot)
    p=Image.new('L',(w+4,h+4)); p.paste(m,(2,2))
    def fn(X,Y):
        x=X[0]; xc=np.clip(x,xs[0],xs[-1]); t,b=ft(xc),fb(xc); return np.broadcast_to((x-xs[0])/(xs[-1]-xs[0])*w+2,X.shape),(Y-t)/(b-t)*h+2
    return deforma(p,fn,sh,n)
def logo(a,M,fill,bordas=(),bisel=0):
    """bordas de fora p/ dentro: (raio, suavidade, cor[, alfa])"""
    y,x=np.nonzero(M>.02); R=int(max([b[0]+b[1] for b in bordas],default=0))+6; J=(slice(max(0,y.min()-R),y.max()+R+1),slice(max(0,x.min()-R),x.max()+R+1)); m=M[J]; q=a[J]; d=nd.distance_transform_edt(m<.5)+(.5-np.clip(m,0,.5)) ; d=np.where(m>=.5,.5-m,d-.5)
    for b in bordas:
        r,s,c=b[:3]; al=(b[3] if len(b)>3 else 1)*np.clip((r+s-d)/max(s,1),0,1); cola(q,al**(1.5 if s>3 else 1),c)
    F_=fill(q.shape) if callable(fill) else np.broadcast_to(np.array(fill,float),q.shape[:2]+(3,)).copy()
    if bisel:
        g=nd.gaussian_filter(np.clip(nd.distance_transform_edt(m>.5),0,bisel*3)/(bisel*3),bisel*.4); gy,gx=np.gradient(g); l=-(gx+gy); F_=np.clip(F_+(l/np.abs(l).max()*95)[...,None],0,255)
    q[...,:3]=q[...,:3]*(1-m[...,None])+F_*m[...,None]; return a
def grad(*cs):
    def f(sh): t=np.linspace(0,len(cs)-1,sh[0]); return np.repeat(np.stack([np.interp(t,range(len(cs)),[c[i] for c in cs]) for i in range(3)],-1)[:,None],sh[1],1)
    return f
def poe(sh,t,fonte,x0,x1,base_,cap,traco=0,cis=0,ang=0,esp=0,maxw=None,alin='e'):
    """linha simples: comeca em x0 (ou centrada em x0..x1), espremida se passar de x1"""
    f=ImageFont.truetype(str(fonte),200); H=-f.getbbox('H',anchor='ls')[1]; w=min((f.getlength(t)+esp*200*len(t))*cap/H,x1-x0); o=x0 if alin=='e' else x0+(x1-x0-w)/2 if alin=='c' else x1-w; e=np.array([np.cos(np.deg2rad(ang)),np.sin(np.deg2rad(ang))]); return linha(sh,t,fonte,(o,base_),(o+e[0]*w,base_+e[1]*w),cap,esp=esp,traco=traco,cis=cis)
hsv=lambda v:(v[...,0],v[...,1],v[...,2])
ouro=lambda v:((v[...,0]>120)&(v[...,0]>v[...,2]*1.5)&(v[...,1]>v[...,2]*1.15)&(v[...,1]>v[...,0]*.55))|(lum(v)>170)
roxo=lambda v:(v[...,2]>v[...,1]*1.6)&(v[...,2]>v[...,0]*1.25)&(v[...,2]>60)|(v[...,:3].min(-1)>200)
def trupe(k=1,n='event1_10_0',a=None):
    a=en(n) if a is None else a; c=lambda *v:tuple(x*k for x in v); sh=a.shape
    a=limpo(n,caixa(sh,c(250,952,1910,1190)),ouro,int(9*k),a=a); a=limpo(n,poli(sh,[c(*p) for p in((912,840),(1185,840),(1235,905),(1290,905),(1330,850),(1500,850),(1500,948),(912,948))]),roxo,int(7*k),a=a)
    M=poe(sh,'Trupe Gramarye',W/'HARNGTON.TTF',922*k,1500*k,926*k,46*k,traco=.022,alin='c',cis=.18); logo(a,M,(70,22,140),[(3*k,6*k,(255,255,255))])
    M=poe(sh,'Zoológico Mágico',W/'OLDENGL.TTF',285*k,1865*k,1130*k,132*k,alin='c',traco=.012); y=(slice(int(980*k),int(1170*k)),); logo(a,M,grad((255,235,140),(250,190,50),(200,120,15),(245,180,50),(170,95,10)),[(6*k,7*k,(255,255,255),.95),(4*k,1,(60,32,8))],bisel=3*k); return a
def carimbo(a,quad_,cor=None,trac=.0,fonte=W/'framd.ttf'):
    m,_,_=flat('CANCELADO',fonte,trac,esp=.02); M=quad(a.shape,m,quad_); return cola(a,M,cor)
def cancelado(k=1,n='event1_10_1'):
    a=trupe(k,n); q=lambda *P_:[(x*k/2,y*k/2) for x,y in P_]; sh=a.shape
    interior=poli(sh,q((862,880),(1552,762),(1588,972),(898,1092))); fora=a[...,:3][interior&(lum(a)>200)]; a[interior,:3]=np.median(fora,0); return a,k
def terra(n,s=1,ox=0,oy=0):
    a=en(n); sh=a.shape; T=lambda x,y:(x*s+ox,y*s+oy)
    amarelo=lambda v:((v[...,0]>120)&(v[...,1]>110)&(v[...,2]<v[...,0]*.62)&(v[...,1]>v[...,0]*.72))|((v[...,1]>215)&(v[...,2]>150)&(v[...,0]<235))|((v[...,1]>v[...,2]*1.02)&(v[...,1]>170)&(v[...,0]<200))
    P_=[T(*p) for p in((290,190),(460,90),(1200,60),(1250,220),(1640,190),(1840,200),(1850,620),(1240,610),(900,600),(330,640))]; a=limpo(n,poli(sh,P_),amarelo,int(np.ceil(13*s)),a=a,cons=caixa(sh,(870,480,1240,575)) if s==1 else None)
    b=[(10*s,10*s,(70,225,205),.9),(4*s,2,(215,255,225))]; F1=grad((255,250,90),(255,225,20),(215,165,0))
    def E(t,xs,tp,bt):
        m,_,_=flat(t,W/'BERNHC.TTF',.0); X=[x*s+ox for x in xs]; return envelope(sh,m,X,[y*s+oy for y in tp],[y*s+oy for y in bt])
    logo(a,E('Terra dos Gramarye',(310,600,900,1200,1500,1810),(225,262,312,335,280,190),(600,556,520,532,580,575)),F1,b,bisel=4*s); logo(a,E('Trucy na',(480,800,1120),(108,138,172),(262,276,300)),F1,b,bisel=3*s); return a
def main(q):
    if 'trupe' in q: salva(nm('event1_10_0'),trupe())
    if 'terra' in q:
        salva(nm('event1_23_1'),terra('event1_23_1')); a=terra('event1_23_0',.62,408,37); sh=a.shape
        az=lambda v:((v[...,2]>v[...,0]*2.2)&(v[...,2]>95)&(v[...,1]<120))|(v[...,:3].min(-1)>232); a=limpo('event1_23_0',caixa(sh,(558,1020,1548,1150)),az,5,a=a); a=limpo('event1_23_0',caixa(sh,(558,1150,1548,1255)),lambda v:v[...,:3].min(-1)>236,5,a=a)
        B_=F/'fot-rodincattleyapro-b.otf'
        for t,x0,x1,cap in (('29',566,646,92),('de abril',654,848,54),('(sáb.)',858,996,50),('–',1012,1052,54),('1.º',1070,1156,92),('de maio',1168,1358,54),('(seg.)',1368,1508,50)): logo(a,poe(sh,t,B_,x0,x1,1130,cap,traco=.012),(22,66,150),[(5,2,(255,255,255))])
        for t,x0,x1,y,al in (('Abertura: 17h',570,850,1183,'e'),('Início do show: 17h30',570,920,1234,'e'),('Antecipado: US$ 30',1180,1535,1183,'d'),('No dia: US$ 33',1200,1535,1234,'d')): logo(a,poe(sh,t,B_,x0,x1,y,29,alin=al),(255,255,255),[(3,5,(70,110,130),.8)])
        salva(nm('event1_23_0'),a)
    if 'samurai' in q:
        n='event2_24_0'; a=en(n); sh=a.shape; r=poli(sh,[(1105,90),(1480,90),(1500,200),(1945,195),(1935,350),(1095,360)])|poli(sh,[(150,925),(620,925),(630,1020),(1060,1015),(1065,1160),(215,1160),(150,1040)])
        ls,A=pilha(base(nm(n))); A=A.astype(float); med=np.median(A[3:],0); mn=np.take_along_axis(A,lum(A).argmin(0)[None,...,None],0)[0]; f_=fundo(base(nm(n)),sem=('de',))[0]; o_=a.copy(); a[r]=med[r]; e=caixa(sh,(0,900,350,998))&r; a[e]=mn[e]; d_=caixa(sh,(1825,150,1950,360))&r; v_=caixa(sh,(1640,262,1935,352))|caixa(sh,(1822,196,1935,352)); a[d_]=o_[d_]; a=preenche(a,v_)
        FM=W/'segoeprb.ttf'; logo(a,poe(sh,'SAMURAI',FM,1140,1470,196,58,cis=.25),(12,12,14),[(4,14,(255,255,255))]); m,_,_=flat('DE AÇO',FM,.02); w=740; h=m.height*w/m.width*.74; y0=212; M=quad(sh,m,[(1160,y0),(1160+w,y0),(1130+w,y0+h),(1130,y0+h)]); logo(a,M,(238,8,10),[(9,16,(255,255,255)),(5,1,(8,8,8))])
        BS=W/'BOOKOSB.TTF'; logo(a,poe(sh,'JUSTICEIRA',BS,176,640,1006,52),(10,185,240),[(3,1,(10,60,140)),(2,1,(10,60,140))]); logo(a,poe(sh,'EMPLUMADA',W/'BOOKOS.TTF',238,1050,1136,100,traco=.01),(22,40,170),[(6,9,(255,255,255))]); salva(nm(n),a)
        n='event2_28_0'; a=en(n); sh=a.shape; ls,A=pilha(base(nm(n))); A=A[[ls.index(l) for l in('en','fr','zhcn','zhtw')]].astype(float); mn=np.take_along_axis(A,lum(A).argmin(0)[None,...,None],0)[0]; ef=A[:2]; me=np.take_along_axis(ef,lum(ef).argmin(0)[None,...,None],0)[0]
        b=a.copy(); r=caixa(sh,(1190,752,1975,870)); g=nd.median_filter(me,(5,5,1)); pr=np.median(a[1160:1200,1300:1900,:3],(0,1)); t=np.clip((np.arange(sh[0])-756)/24,0,1)[:,None,None]; l_=nd.gaussian_filter1d(g[750:757].mean(0),14,axis=0)[None]; g=np.where(t>0,l_*(1-t)+np.append(pr,255)*t,g); w=nd.gaussian_filter(r.astype(float),4)[...,None]; b=b*(1-w)+g*w; r=caixa(sh,(1190,862,1985,1150)); b[r,:3]=pr
        dy=-38; reg=caixa(sh,(1185,849,1975,1135)); S2=np.roll(a,dy,0); R2=np.roll(reg,dy,0); L2=lum(S2); nuc=R2&nd.binary_fill_holes(nd.binary_closing((L2>45)&R2,iterations=5)); al=np.maximum(np.clip((L2-12)/50,0,1)*R2,nd.gaussian_filter(nuc.astype(float),1)*R2)
        topo=np.clip((np.arange(sh[0])-(849+dy))/8,0,1)[:,None]; al=al*topo; b[...,:3]=b[...,:3]*(1-al[...,None])+S2[...,:3]*al[...,None]
        logo(b,poe(sh,'DE AÇO',W/'ariblk.ttf',1290,1810,1142,60,alin='c',esp=.08),grad((250,250,255),(120,125,145),(60,62,80),(170,175,195)),[(8,10,(235,240,255),.8),(4,1,(12,12,20))],bisel=2); salva(nm(n),b)
    if 'visao' in q:
        n='event4_30_0'; a=en(n); sh=a.shape; r=caixa(sh,(1165,190,1880,420))|caixa(sh,(340,750,850,1020)); A=pilha(base(nm(n)))[1].astype(float)
        i=A[...,:3].sum(-1).argmin(0); g=np.take_along_axis(A,i[None,...,None],0)[0]; a[r]=nd.median_filter(g,(3,3,1))[r]
        import reveste6 as rv; M=np.zeros(sh[:2])
        def t(txt,f,bx,gi,tr,am,cor,gl):
            m,X,Y=rv.bloco([txt],bx,f,traco=tr); im=Image.fromarray((m*255).astype('uint8')).rotate(gi,expand=True,resample=Image.BICUBIC); M=Image.new('L',(sh[1],sh[0])); M.paste(im,(int((bx[0]+bx[2]-im.width)/2),int((bx[1]+bx[3]-im.height)/2))); M=rv.rugosa(np.array(M)/255.,am,4); rr=nd.gaussian_filter(np.random.RandomState(4).rand(*sh[:2]),1.6); 
            def fill(s_): y,x=np.nonzero(M>.02); z=rr[y.min()-40:y.min()-40+s_[0],x.min()-40:x.min()-40+s_[1]]; z=np.resize(z,s_[:2]); q=np.clip((np.quantile(rr,cor[2])-z)*cor[3],0,1)[...,None]; return np.array(cor[0],float)*(1-q)+np.array(cor[1],float)*q
            logo(a,M,fill,gl)
        t('Incenso',W/'BOOKOS.TTF',(1200,225,1830,375),-6,.015,1.4,((250,244,232),(250,244,232),0,1),[(2,22,(235,185,40),.75)]); t('Dor',W/'georgia.ttf',(380,775,790,1000),-8,.012,2.6,((250,240,238),(215,120,115),.16,60),[(3,20,(190,20,15),.85)]); salva(nm(n),a)
    if 'dirigivel' in q:
        n='event5_20_0'; a=en(n); sh=a.shape; r=poli(sh,[(1085,255),(1130,250),(1500,440),(1500,540),(1390,520),(1085,350)]); A=pilha(base(nm(n)))[1].astype(float); L=lum(A); g=np.take_along_axis(A,L.argmax(0)[None,...,None],0)[0]; asa=nd.binary_opening(np.abs(A-A[:1]).max(-1).max(0)<8,iterations=9); k=r&~asa; g=nd.median_filter(nd.grey_closing(g,(9,9,1)),(5,5,1)); a[k]=g[k]
        m,_,_=flat('CAPELA VOADORA',W/'CENSCBK.TTF',.012,esp=.03); M=quad(sh,m,[(1105,268),(1470,452),(1468,488),(1098,318)]); cor=(28,62,130); cola(a,M*r*~(nd.binary_erosion(asa&caixa(sh,(1200,440,1600,560)),iterations=2)),cor)
        lat(a,(1002,235.5),(1062,260),17.5,(28,62,125)); salva(nm(n),a)
def lat(a,O,X,cap,corfundo,larga=None,claro=(250,250,250)):
    """RAL -> LATI no corpo do touro: pinta o fundo sobre as letras claras e escreve"""
    O,X=np.array(O,float),np.array(X,float); e=(X-O)/np.hypot(*(X-O)); u=np.array([e[1],-e[0]]); g=cap*.12; pol=poli(a.shape,[O-e*g-u*g,X+e*g-u*g,X+e*g+u*(cap+g),O-e*g+u*(cap+g)])|poli(a.shape,[O-e*4+u*-6,X+e*3+u*-6,X+e*3+u*3,O-e*4+u*3]); m=nd.binary_dilation(pol&(lum(a)>np.dot(corfundo,[.3,.59,.11])+45),iterations=2)&pol; m=nd.binary_dilation(m,iterations=2); preenche(a,m); cola(a,linha(a.shape,'LATI',W/'arialbi.ttf',O,X,cap),claro)
if __name__=='__main__':
    import sys; main(sys.argv[1:])
