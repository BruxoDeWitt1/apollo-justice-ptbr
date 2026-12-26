from espaco5 import *
def q_(A,B_): return cv2.getPerspectiveTransform(np.float32(A),np.float32(B_))
def porta():
    A=[(352,96),(672,96),(672,155.5),(352,155.5)]; o,n=en(P4),ab(P4)
    for N,B_ in (('item4_11_0',[(133.4,107.2),(217.7,97.9),(217.7,119.5),(133.4,127)]),('event4_50_0',[(937.2,434.2),(1095.9,417.7),(1095.9,458.2),(937.2,471.8)])): salva(nm(N),cobre(en(N),o,n,q_(A,B_),(365,98,656,154),oc_=False,folga=1))
    N='image07_00'; a=en(N); r=pol(a,[(1379,67),(1538,53),(1538,85),(1379,98)]); r=pol(a,[(1379.5,67),(1537,52.5),(1537,84.5),(1379.5,97.5)]); fd=np.median(a[r&(a[...,0]<14)][:,:3],0); mm=nd.gaussian_filter(r.astype(float),.7)[...,None]; a[...,:3]=a[...,:3]*(1-mm)+fd*mm; cola(a,emquad(a.shape,'TRANCADA',W/'GOTHIC.TTF',[(1394,70.5),(1526,59),(1526,81),(1394,92.5)],esp=.08,traco=.022),(150,88,92)); salva(nm(N),a)
def fita(d,o,n,H,bx):
    """fita amarela na cena: troca so o que mudou, pulando o que passa na frente"""
    d=d.copy(); sh=(d.shape[1],d.shape[0]); k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),max(.05,.4*(1/k-1))),H,sh,flags=cv2.INTER_CUBIC); z=np.zeros(o.shape[:2]); z[bx[1]:bx[3],bx[0]:bx[2]]=1
    f=lambda v:np.where((v[...,3:]>128),v,np.array((215,190,0,255.))); O2,N2=w(f(o))[...,:3],w(f(n))[...,:3]; v=w((o[...,3]>200)*z)>.97; am=(d[...,0]-d[...,2]>45)|(lum(d)<75); am=~nd.binary_opening(~am,iterations=1); m=v&am; g=np.array([np.median(d[...,q][m&(lum(O2)>120)]/np.maximum(O2[...,q][m&(lum(O2)>120)],20)) for q in range(3)]); g[2]=1
    e=np.abs(O2*g-d[...,:3]).max(-1); print('fita ganho',g.round(2),'erro %.1f'%e[m].mean()); a=nd.gaussian_filter(m.astype(float),.4)[...,None]*m[...,None]; d[...,:3]=d[...,:3]*(1-a)+np.clip(N2*g,0,255)*a; return d
def tunel():
    o,n=en(P3),ab(P3); N='event4_49_0'; d=en(N); H=acha(o,d,(1303,1783,1506,1814),(780,320,1080,380),np.arange(1.0,1.4,.01),'aspecto'); H1=acha(o,d,(1303,1630,1500,1660),(790,270,1060,325),np.arange(1.0,1.4,.01),'aspecto')
    # visor: letras vermelhas transparentes sobre fundo pontilhado -> pinta direto
    k=pol(d,[(806,280),(1052,280),(1052,322),(806,322)]); fundo=d.copy(); vm=k&(d[...,0]>70); f2=d.copy(); f2[vm]=np.nan
    for dx in (8,-8,16,-16,24,-24,32,-32): z=np.isnan(f2[...,0]); f2[z]=np.roll(f2,dx,1)[z]
    f2[np.isnan(f2)]=20; d=f2; sh=(d.shape[1],d.shape[0]); cola(d,np.clip(cv2.warpPerspective((n[...,3]/255*pol(n,[(1296,1620),(1512,1620),(1512,1666),(1296,1666)])).astype(np.float32),H1,sh),0,1),(250,0,14)); d=cobre(d,o,n,H,(1300,1780,1515,1817),oc_=False,folga=1)
    E=np.arange(.3,.6,.005); d=fita(d,o,n,acha(o,d,(456,1214,826,1248),(1240,640,1480,690),E,'aspecto'),(456,1214,826,1248)); d=fita(d,o,n,acha(o,d,(458,1264,826,1287),(1240,660,1480,705),E,'aspecto'),(458,1264,826,1287)); d=fita(d,o,n,acha(o,d,(358,1353,770,1386),(1200,670,1440,715),E,'aspecto'),(354,1352,936,1385)); d=fita(d,o,n,acha(o,d,(364,1409,740,1441),(1200,695,1430,740),E,'aspecto'),(359,1410,934,1440)); salva(nm(N),d)
def esteira():
    N='dtc_move_pic24'; o,n=en(P3),ab(P3); d=en(N); E=np.arange(.17,.225,.0025)
    for cs,cd,bx in (((358,1353,770,1386),(178,364,276,384),(354,1352,936,1385)),((364,1409,740,1441),(178,374,276,394),(359,1410,934,1440)),((456,1214,826,1248),(196,350,290,372),(456,1214,826,1248)),((458,1264,826,1287),(196,360,290,378),(458,1264,826,1287)),((358,1353,560,1386),(456,108,512,124),(354,1352,936,1385)),((364,1409,560,1441),(456,120,512,136),(359,1410,934,1440)),((458,1214,590,1248),(478,98,512,114),(456,1214,826,1248)),((458,1264,590,1287),(478,106,512,118),(458,1264,826,1287))): d=fita(d,o,n,acha(o,d,cs,cd,E,'aspecto'),bx)
    salva(nm(N),d)
def ladder():
    o,n=en(PE),ab(PE); bx=(1757,957,1856,990)
    for N,cd,E in (('event4_43_0',(1640,770,1870,940),np.arange(.6,1,.005)),('dtc_move_pic25',(360,370,470,440),np.arange(.35,.6,.005))): d=en(N); salva(nm(N),cobre(d,o,n,acha(o,d,(1708,886,1898,1026),cd,E,'aspecto'),bx,oc_=False,folga=1))
def fachada():
    N='dtc_move_pic22'; o,n=en(P2),ab(P2); d=en(N); bx=(1022,185,1600,325); E=np.arange(.35,.6,.005)
    d=cobre(d,o,n,acha(o,d,(1026,80,1595,325),(110,250,400,370),E,'aspecto'),bx,oc_=False,folga=1); d=cobre(d,o,n,acha(o,d,(1026,80,1260,325),(385,0,512,118),E,'aspecto'),bx,oc_=False,folga=1); salva(nm(N),d)
    N='event4_40_0'; a=en(N); sh=a.shape; vd=lambda v:(v[...,1]>v[...,0]+8)&(v[...,1]>v[...,2]+8); r=pol(a,[(690,790),(730,795),(810,838),(1020,845),(1020,898),(880,898),(780,888),(690,850)]); a=limpo(N,r,vd,4,a=a); o=en(N)
    X=np.arange(682,1026); T_=np.interp(X,(682,740,806,880,1025),(797,823,845.5,853,851)); B_=np.interp(X,(682,740,806,880,1025),(823,849,869,876.5,876)); T_=nd.gaussian_filter1d(T_,12,mode='nearest'); B_=nd.gaussian_filter1d(B_,12,mode='nearest'); Y=np.arange(sh[0])[:,None]; fx=np.zeros(sh[:2]); fx[:,X]=np.clip(Y-T_+.5,0,1)*np.clip(B_-Y+.5,0,1); br=np.zeros(sh[:2]); br[:,X]=np.clip(Y-B_+.5,0,1)*np.clip(B_+2.2-Y+.5,0,1)
    dentro=np.zeros(sh[:2]); dentro[:,694:1010]=1; dentro=nd.gaussian_filter1d(dentro,2,axis=1); cola(a,br*dentro*.8,(214,216,236)); cola(a,fx*dentro,(98,100,164)); tp=[(700,805),(750,832),(801,848),(880,857),(1006,857)]; bs=[(705,835),(750,862),(801,878),(880,888),(1006,888)]; M=np.zeros(sh[:2])
    for t,X in (('CENTRO',(702,797)),('ESPACIAL',(814,906)),('COSMOS',(918,1006))): M=np.maximum(M,faixa(sh,t,W/'ARIALNB.TTF',X,tp,bs,esp=.05,traco=.03))
    E_=np.zeros(sh[:2])
    for i in range(1,5): E_=np.maximum(E_,nd.shift(M,(i*.8,-i*.5),order=1))
    cola(a,nd.gaussian_filter(np.maximum(E_,borda(M,1)*.9),.4),(66,104,50)); cola(a,M,(160,208,120)); salva(nm(N),a)
def seguranca():
    N='item4_15_0'; a=en(N); o=a.copy(); sh=a.shape; r=pol(a,[(140,330),(330,336),(312,410),(134,402)]); q=nd.binary_dilation(r&(o[...,0]>26),iterations=2)&r; preenche(a,q); M=emquad(sh,'SEGURANÇA',W/'AGENCYR.TTF',[(151,343),(319,349),(305,395),(143,388)],esp=.07,traco=.02); h=nd.gaussian_filter(M,2.2)*.55; cola(a,h,(150,62,36)); cola(a,nd.gaussian_filter(M,.4),(212,94,56)); salva(nm(N),a)
def coberta():
    # escada atras da bancada: so a parte visivel da placa
    FB=W/'FRADMCN.TTF'
    for N,ps,l1,l2,esc_ in (('item4_25_0',[[(224.6,343.2),(251.5,343.2),(251.5,355.3),(224.6,355.3)],[(207.5,343.2),(219,343.2),(219,347.4),(206,344.4)]],(208,249.5,348.6,4.8),(206.5,250.5,355.3,4.8),(38,38,38)),('event4_21_0',[[(897.8,1001.8),(1014,992.2),(1011.5,1009.4),(897.8,1009.4)],[(853,1005.4),(876,1003.6),(876,1009.4),(856,1009.4)]],None,(858,1026,1008.6,18.5),(44,44,44))):
        a=en(N); sh=a.shape; r=np.zeros(sh[:2],bool)
        for p in ps: r|=pol(a,p)
        l=lum(a); t=r&(l>np.percentile(l[r],55)); fd=np.median(a[t][:,:3],0); print(N,fd); y,x=np.nonzero(t); c=[np.linalg.lstsq(np.c_[x,y,np.ones(len(x))],a[y,x,k],rcond=None)[0] for k in range(3)]; Y,X=np.nonzero(r); a[Y,X,:3]=np.stack([np.c_[X,Y,np.ones(len(X))]@k for k in c],1)
        M=poe(sh,'EMERGÊNCIA',FB,l2[0],l2[1],l2[2],l2[3],alin='c',esp=.06)
        if l1: M=np.maximum(M,poe(sh,'ESCADA DE',FB,l1[0],l1[1],l1[2],l1[3],alin='c',esp=.08))
        cola(a,M*r*.95,esc_); salva(nm(N),a)
D={'7':coberta,'1':porta,'2':tunel,'3':esteira,'4':ladder,'5':fachada,'6':seguranca}
if __name__=='__main__': D[sys.argv[1]]()
