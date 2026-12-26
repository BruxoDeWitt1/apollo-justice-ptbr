# AA4: texturas dos itens 3D. Uso: itens4.py 0e 16 25 2d 39 30 2c 19
from cartas4 import *
from cen4c import *
B4=SAI.parent/'base4'
def b0(n): return np.array(Image.open(B4/f'{nm(n)}.png').convert('RGBA')).astype(float)
def fim(n,a,L):
    guarda(a)
    for m,c in L: cola(a,m,c)
    sal(n,a)
def poemasc(sh,m,H): return np.clip(cv2.warpAffine(m.astype(np.float32),np.float32(H),(sh[1],sh[0]),flags=cv2.INTER_CUBIC),0,1)
def f0e():
    n='gs4_itm000e-00'; a=en(n); sh=a.shape; o=en(n); reg=(6,505,246,982); escuro(a,n,reg,claro=False); ch=nd.binary_dilation(np.abs(a-o)[...,:3].max(-1)>5,iterations=2); L=lum(a); d=nd.grey_closing(L,(25,25)); f=(L<165)&caixa(sh,reg).astype(bool); f=nd.binary_dilation(f,iterations=3)&caixa(sh,reg).astype(bool)
    r=np.random.default_rng(3); base=nd.median_filter(np.where(f,d,L),9); a[f,:3]=(base+r.normal(0,1.6,sh[:2]))[f][:,None]
    F=W/'BRUSHSCI.TTF'; M=np.maximum(linha(sh,'Encomenda',F,(150,524),(160,925),62,0,.0),linha(sh,'de Morte',F,(48,585),(60,940),66,0,.0))
    rr=nd.gaussian_filter(r.normal(0,1,sh[:2]),(5,1.4)); rr/=rr.std(); M=np.clip(nd.gaussian_filter(M,.7)*1.25-np.clip(rr-1.1,0,1)*.35*(M>.2),0,1)
    y,x=np.indices(sh[:2]); 
    for X,Y,q in [(196,948,6),(206,962,2.4),(30,900,2.8),(222,522,3)]: M=np.maximum(M,np.clip(q-np.hypot(x-X,y-Y)+.5,0,1))
    fim(n,a,[(M,(4,4,4))])
def f16():
    n='gs4_itm0016-00'; o=en(n); a=en(n); sh=a.shape; J=np.s_[40:350,310:735]
    def fill(v): v=v.astype(float); return np.clip((210-v[...,2])/190,0,1)*(v[...,0]>225)
    E,Fr=fill(o),fill(lg(n,'fr')); reg=caixa(sh,(312,52,722,346)).astype(bool)
    le,_=nd.label((E>.45)&reg); lf,_=nd.label((Fr>.45)&reg)
    def comp(l,A,pts):
        k={l[y,x] for x,y in pts}-{0}; return A*nd.binary_dilation(np.isin(l,list(k)),iterations=2)
    show=comp(le,E,[(420,300),(480,260),(550,302),(620,290),(490,205),(650,226)]); mag=comp(le,E,[(330,150),(480,95),(520,195),(560,130),(600,155),(588,72),(620,110),(630,150)]); arc=comp(le,E,[(555,330),(500,325)]); gd=nd.find_objects(nd.label(Fr>.45)[0])
    np.save(__import__('os').environ['S']+'/lf.npy',lf)
    de=comp(lf,Fr,[p for p in DE]); print([np.argwhere(m>.4).min(0).tolist()+np.argwhere(m>.4).max(0).tolist() for m in (show,mag,arc,de) if m.any()])
    aa=mag*regiao(sh,[(446,70),(497,70),(499,120),(496,150),(440,150),(441,128)])
    def af(k,ang,src,dst):
        c,s_=np.cos(np.radians(ang))*k,np.sin(np.radians(ang))*k; return [[c,-s_,dst[0]-c*src[0]+s_*src[1]],[s_,c,dst[1]-s_*src[0]-c*src[1]]]
    T1=np.maximum(poemasc(sh,show,af(.80,0,(387,308),(345,156))),poemasc(sh,de,af(1.0,0,DEo,(596,158))))
    k=.92; T2=np.maximum(poemasc(sh,mag,af(k,0,(325,165),(343,286))),poemasc(sh,aa,af(k,8,(443,145),(618,281))))
    y,x=np.indices(sh[:2]); q=np.clip(6.2-np.abs((x-(491))*.75+(y-207)*.66),0,1)*np.clip(12-np.abs((x-491)*.66-(y-207)*.75),0,1); T2=np.maximum(T2,q)
    T3=poemasc(sh,arc,af(1,0,(500,320),(500,326)))
    T=np.maximum.reduce([T1,T2,T3]); 
    # fundo
    br=lambda v,e,g=7:nd.binary_dilation((e>.2)|((v[...,:3].min(-1)>226)&(nd.uniform_filter((v[...,:3].min(-1)>226)*1.,7)>.6)),iterations=g)&reg
    lt=br(o,E); v=lg(n,'fr').astype(float); lt2=br(v,Fr,12); so=lt&~lt2; a[so]=v[so]; H=lt&lt2; H=nd.binary_dilation(H,iterations=2)&reg&lt
    from scipy.sparse import coo_matrix; from scipy.sparse.linalg import spsolve
    med=nd.median_filter(a[...,:3],(21,21,1)); p=np.argwhere(H); ix=-np.ones(sh[:2],int); ix[H]=np.arange(len(p)); rr,cc,vv=[],[],[]; b=np.zeros((len(p),3))
    for dy,dx in((0,1),(1,0),(0,-1),(-1,0)): q=p+[dy,dx]; t=ix[q[:,0],q[:,1]]; k_=t>=0; rr.append(np.flatnonzero(k_)); cc.append(t[k_]); vv.append(-np.ones(k_.sum())); b[~k_]+=np.where((np.abs(med-a[...,:3]).max(-1)>10)[q[~k_][:,0],q[~k_][:,1]][:,None],med[q[~k_][:,0],q[~k_][:,1]],a[q[~k_][:,0],q[~k_][:,1],:3])
    A=coo_matrix((np.concatenate(vv+[4*np.ones(len(p))]),(np.concatenate(rr+[np.arange(len(p))]),np.concatenate(cc+[np.arange(len(p))])))).tocsc(); a[H,:3]=np.stack([spsolve(A,b[:,c]) for c in range(3)],1)
    d_=nd.median_filter(a[...,:3],(25,25,1)); d_=nd.gaussian_filter(d_,(3,3,0)); w=nd.gaussian_filter((lt&(np.abs(d_-a[...,:3]).max(-1)>5))*1.,1.5)[...,None]*lt[...,None]; a[...,:3]=a[...,:3]*(1-w)+d_*w
    stub=caixa(sh,(758,32,1020,381)).astype(bool)&~caixa(sh,(820,150,952,260)).astype(bool)&~caixa(sh,(752,91,1020,102)).astype(bool)&~caixa(sh,(752,138,1020,149)).astype(bool); a[stub,:3]=255
    guarda(a)
    ct=np.clip(10.5-nd.distance_transform_edt(T<.5),0,1); cola(a,ct,(255,255,255))
    g=np.zeros(sh[:2]); g=np.where(T1>.02,(y-62)/88.,g); g=np.where(T2>.02,(y-192)/108.,g); g=np.where(T3>.02,.35-.0*(y),g); g=np.clip(g,0,1)[...,None]; cor=np.where(g<.5,np.array([255,70,0.])*(1-2*g)+np.array([255,140,0.])*2*g,np.array([255,140,0.])*(2-2*g)+np.array([255,250,0.])*(2*g-1)); a[...,:3]=a[...,:3]*(1-T[...,None])+cor*T[...,None]
    N=W/'ARIALN.TTF'
    for t,x0,x1,yb,h,e in [('Show de Mágica',782,994,80,27,.008),('Valant Gramarye em Cena',762,1015,127,21,0),('Local: Coliseu do Sol',778,998,286,22,.0),('Abertura às 10h00',790,986,319,22,.0),('$70,00',834,943,374,31,.008)]: cola(a,linha(sh,t,N,(x0,yb),(x1,yb),h,0,e),(8,8,8))
    sal(n,a)
DE=[(513,156),(530,200),(500,215),(555,215)]; DEo=(489,229)
def f25():
    n='gs4_itm0025-00'; a=en(n); sh=a.shape; L=[lg(n,l).astype(float) for l in('en','fr','de')]; W_=np.s_[240:345,1560:1940]; ink=lambda v:(v[...,0]-v[...,2]>92)|(lum(v)>128); K=[nd.binary_dilation(ink(v[W_]),iterations=4) for v in L]; g=a[W_].copy(); ok=~K[0]
    for v,k in zip(L[1:],K[1:]): u=~ok&~k; g[u]=v[W_][u]; ok|=u
    t=cv2.inpaint(g[...,:3].clip(0,255).astype(np.uint8),(~ok).astype(np.uint8),5,cv2.INPAINT_TELEA); hi=np.roll(L[0][...,:3]-nd.gaussian_filter(L[0][...,:3],(5,5,0)),(90,0),(0,1))[W_]; g[~ok,:3]=np.clip(nd.gaussian_filter(t.astype(float),(2,2,0))+hi,0,255)[~ok]; a[W_]=g; guarda(a)
    m=[np.clip(nd.gaussian_filter(nd.binary_dilation(ink(v),iterations=1)*1.,.8)*1.3,0,1)*1. for v in L[:2]]
    def cop(q,x0,x1,dx,dy=0,y0=258,y1=332):
        S_=np.s_[y0:y1,x0:x1]; D_=np.s_[y0+dy:y1+dy,x0+dx:x1+dx]; w=m[q][S_][...,None]; a[D_][...,:3]=a[D_][...,:3]*(1-w)+L[q][S_][...,:3]*w
    cop(0,1604,1660,-6); cop(0,1669,1708,-10); cop(0,1707,1762,-3); cop(0,1770,1826,-6); cop(0,1669,1708,157); cop(1,1636,1673,246,-1)
    y,x=np.indices(sh[:2]); q=lambda dy:np.clip(4.2-np.abs((x-1738)*.6+(y-dy-250)*.8),0,1)*np.clip(9.5-np.abs((x-1738)*.8-(y-dy-250)*.6),0,1); cola(a,q(1.6),(214,200,150)); cola(a,q(0),(143,114,8))
    # pagina
    r=(1448,985,1965,1700); o=L[0]; esc=nd.binary_dilation((lum(nd.grey_closing(lum(o)[...,None].repeat(3,-1),(41,41,1)))-lum(o)>5),iterations=3)&caixa(sh,r).astype(bool); J=np.s_[960:1730,1420:2000]; ok=(~esc[J])*1.
    for c in range(3): v=o[J][...,c]; f=nd.gaussian_filter(v*ok,(14,5))/np.maximum(nd.gaussian_filter(ok,(14,5)),1e-6); a[J][...,c]=np.where(esc[J],f,a[J][...,c])
    T=[t[0] for t in diario()]; M=np.zeros(sh[:2])
    for t,yb in zip(T,[1030,1110,1190,1269,1349,1428,1508,1590,1668]): M=np.maximum(M,escr(sh,t,(1457,yb),0,31,k=.86,cis=.1,lim=500))
    cola(a,nd.gaussian_filter(M,.6)*.92,(78,80,82)); sal(n,a)
def f2d():
    n='gs4_itm002d-00'; a=en(n); sh=a.shape; o=en(n)
    # OFICIAL: sai um F, o resto se redistribui por dentro da moldura
    x0,x1=114,159; tir=o[640:890,x0:x1].copy(); bg=np.median(o[660:880,166:172,:3].reshape(-1,3),0); a[661:869,x0+1:x1-2,:3]=bg+np.random.default_rng(1).normal(0,.5,(208,x1-x0-3,1)); I=lambda y,yy,h:(y,yy,h)
    for y,h,yy in LET: s=o[y:y+h,x0+1:x1-2,:3]; dx=0; a[yy:yy+h,x0+1:x1-2,:3]=np.minimum(a[yy:yy+h,x0+1:x1-2,:3],s)
    # assinatura
    liso(a,(298,848,366,954),lambda v:lum(v)<154,3,3); M=escr(sh,'Celestini',(322,846),90,20,k=1.0,cis=.1,traco=.02,lim=92); fim(n,a,[(nd.gaussian_filter(M,.5)*.9,(52,52,52))])
LET=[(661,28,663),(690,27,697),(750,16,733),(767,28,755),(797,41,791),(839,29,837)]
def f39():
    n='gs4_itm0039-00'; a=en(n); sh=a.shape; o=en(n); R=[(312,1200),(452,1158),(590,1650),(452,1700)]; 
    G=regiao(sh,R)>.5; L=lum(nd.gaussian_filter(o,(1,1,0))); ink=G&(L<168)&(o[...,0]-o[...,2]>14); ink=nd.binary_dilation(nd.binary_opening(ink,iterations=2),iterations=9)&G; sm=nd.gaussian_filter(a[...,:3],(1.5,6,0)); hi=np.roll(a[...,:3]-nd.gaussian_filter(a[...,:3],(6,6,0)),-230,1)
    for y in np.flatnonzero(ink.any(1)):
        w=ink[y]; l,k=nd.label(w)
        for q in nd.find_objects(l): x0,x1=q[0].start,q[0].stop; t=np.linspace(0,1,x1-x0)[:,None]; a[y,x0:x1,:3]=sm[y,x0-1]*(1-t)+sm[y,x1]*t
    f=nd.gaussian_filter(a[...,:3],(4,2,0)); w=nd.gaussian_filter(ink*1.,1.5)[...,None]; a[...,:3]=np.clip(a[...,:3]*(1-w)+(f+hi*.9)*w,0,255)
    M=linha(sh,'Amostra',W/'../../Windows/Fonts/ARLRDBD.TTF',(345,1212),(470,1668),92,0,0); return n,a,o,M
def f39b():
    n,a,o,M=f39(); r=np.random.default_rng(5); t=nd.gaussian_filter(r.normal(0,1,M.shape),6); t/=t.std(); M=np.clip(nd.gaussian_filter(M,1.6)*(.86+.1*t),0,.95); fim(n,a,[(M,(98,50,30))])
def f30():
    n='gs4_itm0030-03'; a=en(n); o=en(n); a[728:796,694:838]=np.median(o[724:727,700:830].reshape(-1,4),0); s=o[730:794,696:808].copy(); s[:26,95:]=a[728,800]; k=np.s_[730:794,696+16:808+16]; a[k]=s; sal(n,a)
    n='gs4_itm0030-04'; a=en(n); sh=a.shape; reg=(360,560,660,665); escuro(a,n,reg,claro=True); f=np.median(a[562:572,:,:3],0); a[565:664,360:660,:3]=f[None,360:660]; M=linha(sh,'SOPA',W/'../../Windows/Fonts/ARLRDBD.TTF',(378,651),(655,651),78,.0,0); guarda(a); cola(a,M*.72,(255,246,214)); sal(n,a)
    n='gs4_itm0030-02'; a=en(n); sh=a.shape; F=lambda y:60+(y-365)/3.23; J=np.s_[125:200,869:926]; p=np.median(a[125:200,868:870,:3],1); a[J][...,:3]=nd.gaussian_filter1d(p,1.5,axis=0)[:,None]; M=np.zeros(sh[:2]); A=W/'ARIALN.TTF'
    for t,x,yb,x1 in [('Menu',871,139,898),('- Lámen',874,153.5,916),('- Lámen',874,167,916),('- Lámen',874,181,916),('- Onigiri',874,195,914)]: M=np.maximum(M,linha(sh,t,W/'arial.ttf',(x,yb),(x1,yb),8.4,0,.01))
    fim(n,a,[(M*.88,(78,74,66))])
def f2c():
    n='gs4_itm002c-00'; a=b0(n) if (B4/f'{nm(n)}.png').exists() else ab(n); print(a.shape)
def f19():
    n='gs4_itm0019-00'; a=b0(n); sh=a.shape; o=en(n); G=np.stack([o]+[lg(n,l) for l in('fr','de','ko','zhcn')]); br=G[...,:3].max(0); zone=np.zeros(sh[:2],bool); zone[395:490,150:470]=1; esc=lum(a)<150; t=nd.binary_dilation(esc,iterations=2); m=zone&~t; a[m,:3]=np.where(lum(br)[m][:,None]>225,255,197 if 0 else np.median(o[330:360,60:90,:3].reshape(-1,3),0)); 
    a[150:235,590:930,:3]=255 if 0 else a[150:235,590:930,:3]; w=np.s_[180:320,585:965]; bb=nd.binary_dilation; ink=lum(a)<200; l,k=nd.label(bb(ink,iterations=1)); s=nd.find_objects(l)
    for i,q in enumerate(s):
        if q[0].start>170 and q[0].stop<330 and q[1].start>560 and q[1].stop<970: a[q][l[q]==i+1,:3]=255
    F=W/'../../Windows/Fonts/arial.ttf'; M=np.maximum(linha(sh,'“Pago bem por',B4.parent.parent.parent/'fontes/fot-seuratpron-m.otf',(588,232),(915,232),36,0,.015),linha(sh,'informação”',B4.parent.parent.parent/'fontes/fot-seuratpron-m.otf',(622,302),(900,302),36,0,.015)); fim(n,a,[(M,(22,22,24))])
if __name__=='__main__':
    for x in sys.argv[1:]: globals()['f'+x]()
