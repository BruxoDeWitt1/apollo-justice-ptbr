from clinica import *
ARI=W/'arialbi.ttf'; CUR=W/'segoesc.ttf'; MIS=W/'MISTRAL.TTF'
def porhomog(nt,nb,src,dst,ajusta=True):
    t=abre(nt); g=abre(nb); nv=abre2(nb); d=np.abs(nv-g)[...,:3].max(2); Y,X=np.mgrid[0:t.shape[0],0:t.shape[1]]; D=np.array(dst,float); r=np.hypot(*(D[1]-D[0]))/np.hypot(*(np.array(src[1])-src[0]))
    uv=lambda H,X,Y:((H[0,0]*X+H[0,1]*Y+H[0,2])/(H[2,0]*X+H[2,1]*Y+1),(H[1,0]*X+H[1,1]*Y+H[1,2])/(H[2,0]*X+H[2,1]*Y+1))
    S=nd.binary_erosion(poli(t.shape,dst),iterations=8); ys,xs=np.nonzero(S); lg=nd.gaussian_filter(lum(g),.5/r); lt=lum(t)[S]
    c=lambda p:np.abs(bil(lg,*uv(homog(src,p.reshape(4,2)),xs,ys))-lt).mean(); e0=c(D.ravel()); p=D.ravel()
    for st in(3,1): p=minimize(c,p,method='Nelder-Mead',options=dict(maxiter=1500,maxfev=1500,xatol=.01,fatol=.001,initial_simplex=np.vstack([p]+[p+st*np.eye(8)[i] for i in range(8)]))).x
    print(nt[-30:],'erro %.1f -> %.1f'%(e0,c(p))); u,v=uv(homog(src,p.reshape(4,2)),X,Y)
    m=np.clip(bil(nd.gaussian_filter(nd.grey_dilation(d,(13,13)),2),u,v)/12,0,1)*nd.binary_erosion(poli(t.shape,p.reshape(4,2)),iterations=5); o=t.copy()
    for k in range(3): o[...,k]=o[...,k]*(1-m)+bil(nd.gaussian_filter(nv[...,k],.38/r),u,v)*m
    salva(nt,o)
def carta(n,reg,O,X,alt,cor,t='Trácio Falsetti',thr=150,larg=None,cis=.12,blur=0,fonte=MAO,d=3,traco=.006,alfa=1,ja=False,base=None):
    a=abre(n) if base is None else base; sh=a.shape; o=limpa(a,poli(sh,reg),lambda z:lum(z)<thr,abre(n[:-3]) if ja else None,d); al=linha(sh,t,fonte,O,X,alt,cis=cis,larg=larg,traco=traco)
    if blur: al=nd.gaussian_filter(al,blur)
    cola(o,al*alfa,cor); salva(n,o); return o
if __name__=='__main__':
    # cartao 1
    n=A+'itm0018__textures__gs4_itm0018-00_iml4.en'; a=abre(n); sh=a.shape; o=a.copy()
    per=min(np.arange(40,110,.1),key=lambda p:np.abs(a[5:128,130:222,:3]-np.stack([nd.map_coordinates(a[5:128,:,k],np.mgrid[0:123,130:222]+np.array([0,-p])[:,None,None],order=1) for k in range(3)],-1)).mean()); print('periodo',per)
    for x in range(290,745):
        k=np.ceil((x-222)/per); 
        for c in range(3): o[34:106,x,c]=nd.map_coordinates(a[0:132,:,c],[np.arange(34,106),np.full(72,x-k*per)],order=1)
    sg=lambda t,O,X,h:linha(sh,t,SEU,O,X,h,esp=.12,traco=.035)
    L=sg('ESTÚDIO TRÁCIO',(318,88),(800,88),33); cola(o,np.clip(nd.gaussian_filter(nd.grey_dilation(L,(9,9)),.8),0,1),(255,255,255)); cola(o,L,(0,0,0))
    o=limpa(o,caixa(sh,(524,240,810,312)),lambda z:lum(z)<110,None,3); cola(o,sg('FALSETTI',(533,298),(820,298),44),(0,0,0))
    o=limpa(o,caixa(sh,(470,735,752,795.5)),lambda z:lum(z)<200,None,3); cola(o,sg('FALSETTI',(484,795),(768,795),44),(0,0,0))
    for x0,y0,x1,y1 in((236,49,278,91),(733,799,772,839)):
        cola(o,caixa(sh,(x0,y0,x1,y1))*1.,(255,29,0)); w=x1-x0; cx=(x0+x1)/2; cola(o,linha(sh,'T',F/'fot-yoongothic790.otf' if 0 else W/'ariblk.ttf',(cx-w*.36,y1-5),(cx+w*.36,y1-5),w*.74),(255,255,255))
    salva(n,o); porhomog(G+'08_thumbnail__evidence__it0023_iml3.en',n,[(0,0),(1024,0),(1024,512),(0,512)],[(118,128),(500,205.5),(457.5,400.5),(8,289)])
    mostra(n,(0,0,1024,1024),.7,'r1'); mostra(G+'08_thumbnail__evidence__it0023_iml3.en',(0,100,512,420),1.6,'r2')
    # cartao 2
    n=A+'itm0019__textures__gs4_itm0019-00_iml4.en'; a=abre(n); sh=a.shape; o=limpa(a,caixa(sh,(50,350,505,500)),lambda z:lum(z)<165,abre(n[:-3]),3)
    cola(o,linha(sh,'Jornalista Freelancer',F/'fot-rodincattleyapro-b.otf',(62,376),(338,376),19),(0,0,0))
    cola(o,linha(sh,'Clarêncio',ARI,(60,436),(318,436),42,traco=.01),(0,0,0)); cola(o,linha(sh,'Escovani',ARI,(60,492),(306,492),42,traco=.01),(0,0,0)); salva(n,o)
    porhomog(G+'08_thumbnail__evidence__it0024_iml3.en',n,[(41,160),(512,160),(512,673),(41,673)],[(227.5,61),(475,108.5),(404,332),(112.5,265.5)])
    mostra(n,(0,0,512,1024),.8,'r3'); mostra(G+'08_thumbnail__evidence__it0024_iml3.en',(0,30,512,480),1.6,'r4')
    # cartao rasgado
    n=G+'08_thumbnail__evidence__it0030_iml3.en'; a=abre(n); sh=a.shape; pt=lambda *p:[(x/2,y/2+150) for x,y in p]
    R1=poli(sh,pt((108,96),(262,90),(240,136),(220,150),(112,150))); R2=poli(sh,pt((434,138),(630,138),(606,190),(445,182))); R3=poli(sh,pt((706,216),(836,226),(834,250),(712,250)))
    o=limpa(a,R1|R2|R3,lambda z:lum(z)<150,None,1); c1=poli(sh,pt((108,60),(262,60),(262,92),(232,132),(222,160),(112,160)))
    al=linha(sh,'larên',ARI,(55,221),(131,219.5),20)*c1+linha(sh,'scova',ARI,(315,221),(215,221),21)*poli(sh,pt((440,60),(625,60),(606,190),(434,180)))+linha(sh,'ornalista',F/'fot-rodincattleyapro-b.otf',(354,270.5),(419,274),10,cis=.15)*R3
    cola(o,al*np.clip((lum(o)-90)/60,0,1),(0,0,0))
    m=Image.new('L',(sh[1]*4,sh[0]*4)); D=ImageDraw.Draw(m)
    for ls in(((112,96),(105,112),(104,138),(114,154)),((290,92),(262,108),(234,140),(236,160))): D.line([(x*4,y*4) for x,y in pt(*ls)],fill=255,width=13,joint='curve')
    for ls in(((441,100),(440,125),(426,150),(427,178),(446,194)),((644,140),(622,158),(606,188)),((852,222),(842,240),(834,262))): D.line([(x*4,y*4) for x,y in pt(*ls)],fill=205,width=12,joint='curve')
    cola(o,np.array(m.resize((sh[1],sh[0]),Image.LANCZOS))/255.,(0,0,0)); salva(n,o); mostra(n,(30,150,470,370),2.2,'r5')
    # cartas
    az=(62,82,108); E=G+'04_cutscene__eventcut__bg_evt'
    carta(E+'33_iml3.en',[(735,255),(1240,255),(1240,345),(735,345)],(742,329),(1350,329),60,az); mostra(E+'33_iml3.en',(500,200,1650,520),.9,'r6')
    carta(E+'72_iml3.en',[(815,170),(1225,245),(1225,325),(815,262)],(828,241),(1290,325),53,az); mostra(E+'72_iml3.en',(600,100,1650,600),.8,'r7')
    m=G+'05_minigame__poison__letter__d_bg09_iml3.en'; carta(m,[(820,195),(1205,265),(1205,340),(815,280)],(836,265),(1262,341),48,(9,20,20),thr=62); mostra(m,(600,100,1650,600),.8,'r8')
    for m,r in((E+'73_iml3.en','r9'),(G+'05_minigame__xray__x05_05_iml3.en','r10')):
        a=abre(m); a[331:341,797:1185,:3]=248; o=carta(m,[(797,336),(1185,336),(1185,392),(797,392)],(808,374),(1290,374),46,(48,48,48),thr=215,alfa=.85,base=a); mostra(m,(600,280,1500,700),1,r)
    carta(E+'3e_iml3.en',[(1222,1060),(1690,1060),(1690,1150),(1222,1150)],(1150,1134),(1690,1134),60,(42,36,32),thr=118); mostra(E+'3e_iml3.en',(350,850,1800,1250),.8,'r11')
    carta(E+'4e_iml3.en',[(1443,1000),(1655,1000),(1655,1086),(1443,1086)],(1452,1064),(1645,1026),40,(128,84,44),t='Falsetti',thr=235,fonte=MIS,traco=0,d=4); mostra(E+'4e_iml3.en',(1000,700,1700,1100),1,'r12')
    miniatura('gui__launcher__2_museum__21_gallery__tex__artview__gs4_eventcut__bg_evt4e_thumb_iml3.en',E+'4e_iml3.en',.2217,0,0)
    # envelope
    n=A+'itm001b__textures__gs4_itm001b-00_iml4.en'; carta(n,[(202,532),(258,532),(258,758),(202,758)],(244,748),(241,540),30,(70,18,20),thr=100,fonte=CUR,blur=1.7,alfa=1,traco=.035,d=4); mostra(n,(150,500,350,800),2,'r13')
    n=G+'08_thumbnail__evidence__it0026_iml3.en'; carta(n,[(136,243),(243,203),(249,220),(141,269)],(141,264),(252,220),15,(70,18,20),thr=100,fonte=CUR,blur=.8,traco=.035,d=3); mostra(n,(90,140,420,330),2.5,'r14')
    n=A+'itm002c__textures__gs4_itm002c-00_iml4.en'; carta(n,[(808,850),(1002,850),(1002,897),(808,897)],(800,887),(995,884),28,(98,92,12),thr=138,fonte=CUR,blur=.6,traco=.01,d=3); mostra(n,(700,800,1024,950),2.5,'r15')
