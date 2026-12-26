# AA5: festival da escola (placas do corredor, letreiros do palco, faixas do patio)
from cen import *
F1='gs5_bg0302_01_bm_nomip'; F0='gs5_bg0302_00_bm_nomip'; F5='gs5_bg0300_05_bm'; F3='gs5_bg0303_02_bm_nomip'; KR=W/'ITCKRIST.TTF'
def T(a,M,cor,b=()):
    """letra com contornos: b=[(raio,cor)...] de fora para dentro"""
    guarda_=0
    for r,c in b: cola(a,nd.gaussian_filter(borda(M,r),.45),c)
    cola(a,M,cor); return a
def g_(a,b): guarda(a,(slice(b[1],b[3]),slice(b[0],b[2])))
def corredor():
    o=en(F1); a=o.copy(); sh=a.shape
    # cantina
    r=pol(a,[(774,190),(800,172),(860,160),(968,166),(985,205),(975,252),(930,262),(932,292),(838,300),(824,262),(780,262)]); ver=(o[...,0]>150)&(o[...,1]<110)&(o[...,2]<110)&r; pl=borda(ver.astype(float),7.5); g_(a,(765,150,990,310)); hal=np.array((222,228,240.)); cola(a,nd.gaussian_filter(pl,.4),hal)
    M=np.maximum(emquad(sh,'Cantina da',KR,[(787,206),(958,182),(965,224),(797,250)],traco=.02),emquad(sh,'Justiça',KR,[(828,249),(936,237),(941,274),(840,287)],traco=.02)); T(a,M,(193,62,60),[(6.5,hal)])
    # curry
    r=pol(a,[(1032,60),(1100,30),(1150,34),(1152,140),(1100,141),(1080,152),(1052,160),(1032,135)]); t=lambda v:((v[...,0]>200)&(v[...,1]>190))|(lum(v)<62); a=limpo(F1,r,t,2,a=a); zq=nd.gaussian_filter(pol(a,[(1058,141),(1122,138),(1122,168),(1058,168)]).astype(float),.6)[...,None]; a=a*(1-zq)+lg(F1,'zhcn')*zq; zq=nd.gaussian_filter(pol(a,[(1066,137),(1101,137),(1097,141),(1090,147.5),(1084,152),(1066,154)]).astype(float),.4)[...,None]; a[...,:3]=a[...,:3]*(1-zq)+np.median(o[pol(o,[(1120,125),(1135,125),(1135,135),(1120,135)])][:,:3],0)*zq; g_(a,(1020,20,1170,210))
    M=np.maximum(linha(sh,'Curry',KR,(1047,107),(1121,72),31,traco=.045),linha(sh,'Culpado',KR,(1057,146),(1144,106),25,traco=.045)); T(a,M,(255,246,38),[(3.2,(24,34,26))])
    # show
    r=pol(a,[(1257.5,76),(1340,76),(1335,118),(1251,118)]); q=nd.binary_dilation(r&(o[...,0]>o[...,2]+15),iterations=2)&r; preenche(a,q); g_(a,(1240,70,1345,125)); T(a,emquad(sh,'SHOW',W/'FRADMCN.TTF',[(1263,82),(1335,82),(1330,113),(1257,113)],esp=.03),(255,240,48))
    # exposicao
    roxo=lambda v:(v[...,2]>v[...,1]+45); r=pol(a,[(1018,255),(1165,262),(1165,425),(1018,415)]); ls,A_=pilha(base(nm(F1))); de,fr=lg(F1,'de'),lg(F1,'fr'); br=pol(a,[(1016,190),(1088.5,190),(1088.5,331),(1016,324)])|pol(a,[(1090,332),(1172,340),(1172,500),(1090,500)])
    z=pol(a,[(1020,262),(1163,270),(1163,328),(1092,321),(1086,320),(1020,314)]); z2=pol(a,[(1020,340),(1084,345),(1092,347),(1163,352),(1163,412),(1020,402)]); p=np.median(o[pol(a,[(1025,215),(1080,218),(1080,255),(1025,252)])][:,:3],0); bco=np.array((255,255,255.))
    for zz in (z,z2):
        for m,c in ((zz&br,p),(zz&~br&~pol(a,[(1088,300),(1091.5,300),(1091.5,420),(1088,420)]),bco)): a[m,:3]=c
    x=1089; s=(o[210:260,x-1:x+2,:3]).mean(0); s2=(o[430:455,x-1:x+2,:3]).mean(0); a[262:322,x-1:x+2,:3]=s; a[344:412,x-1:x+2,:3]=s2; g_(a,(1010,250,1175,440))
    M=np.maximum(emquad(sh,'Exposição',W/'CENTURY.TTF',[(1023,270),(1158,284),(1158,319),(1023,307)],traco=.004),emquad(sh,'de Arte',W/'CENTURY.TTF',[(1040,353),(1150,365),(1150,402),(1040,392)],traco=.004)); esc=np.clip((255-a[...,1:2])/(255-p[1]),0,1); a[...,:3]=a[...,:3]*(1-M[...,None])+(p*(1-esc)+bco*esc)*M[...,None]
    # cafe
    r=pol(a,[(1229.5,447),(1336,428),(1386,640),(1262,655),(1251,580)]); r&=~pol(a,[(1322,410),(1345,410),(1392,640),(1384,660)]); t=lambda v:(v[...,1]>95)&(v[...,2]>75)&~((v[...,0]>v[...,1]*1.9)&(v[...,2]>v[...,1]*1.3)); a=limpo(F1,r,t,2,a=a); g_(a,(1215,410,1400,670)); FC=W/'CALISTB.TTF'
    M=sum(linha(sh,s,FC,O,X,h,perp=(-.16,-1)) for s,O,X,h in (('Café',(1247,489),(1318,474),29),('Réu-',(1262,540),(1335,525),29),('Quintado',(1263,592),(1359,572),25))); T(a,np.clip(M,0,1),(250,250,248))
    # festival escolar
    de=lg(F1,'de'); Y=np.arange(sh[0])[:,None]; nl=lambda v:~((v[...,0]>175)&(v[...,1]>50)&(v[...,1]<v[...,0]*.68)&(v[...,2]<95)); fl=nd.binary_dilation(nd.binary_opening(nl(de)&((Y>748)|(Y<668)),iterations=1),iterations=1); r=pol(a,[(664,655),(966,655),(966,770),(664,770)])&~fl
    t2=lambda v:((v[...,2]>85)|((v[...,0]>200)&(v[...,1]>165))); 
    a=limpo(F1,r,t2,3,a=a); g_(a,(655,650,975,775)); FF=W/'comicbd.ttf'; M=np.maximum(poe(sh,'FESTIVAL',FF,686,946,704,34,traco=.02,alin='c',esp=.09),poe(sh,'ESCOLAR',FF,686,946,755,34,traco=.02,alin='c',esp=.09)); k=(~nd.binary_erosion(fl)).astype(float)
    b=a.copy(); T(b,M,(255,226,52),[(8,(255,240,246)),(4.6,(240,30,130))]); a[...,:3]=a[...,:3]*(1-k[...,None])+b[...,:3]*k[...,None]
    # simulacao
    r=pol(a,[(536,882),(660,894),(850,884),(856,920),(660,930),(534,920)]); o2=a.copy(); t=lambda v:(v[...,0]>105)&(v[...,3]>200); a=limpo(F1,r,t,2,a=a,langs=['en','fr','de','ko']); a=pinta_(a,o2,faixa(sh,'SIMULAÇÃO',W/'CENTAUR.TTF',(556,834),[(541,889),(690,899),(845,889)],[(541,915),(690,923),(845,914)],esp=.13,traco=.012),r,cor=(240,246,255))
    # sala de espera
    r=pol(a,[(952,914),(1088,914),(1088,960),(952,960)]); q=nd.binary_dilation(r&(lum(o)<128),iterations=3)&r; o2=a.copy(); preenche(a,q); FS=F/'fot-seuratpron-m.otf'; M=np.maximum(poe(sh,'Sala de',FS,955,1075,933,16,alin='e'),poe(sh,'Espera',FS,955,1079,954,15,alin='d')); return pinta_(a,o2,M,r,cor=(38,33,26))
def cachorro():
    o=en(F0); a=o.copy(); sh=a.shape; r=pol(a,[(299,1507),(455,1390),(464,1435),(420,1470),(400,1482),(314,1568)]); q=nd.binary_dilation(r&(o[...,2]>95)&(o[...,2]>o[...,1]*.9),iterations=3)&r; preenche(a,q); g_(a,(280,1360,480,1620))
    return T(a,emquad(sh,'DOGÃO CULPADO',W/'FRAHV.TTF',[(309,1515),(453,1401),(459,1432),(318,1549)],esp=.02,traco=.02),(200,190,214))
def palco():
    o=en(F5); a=o.copy(); sh=a.shape; r=pol(a,[(34,45),(1000,45),(1000,150),(34,150)]); t=lambda v:((v[...,2]>150)&(v[...,0]<170)&(v[...,1]<150))|((v[...,0]>215)&(v[...,1]<165)&(v[...,2]<95)); tr=lambda v:nd.binary_dilation(t(v),iterations=10)
    a=limpo(F5,r,tr,3,a=a); g_(a,(0,20,1024,170)); b=a.copy(); T(b,faixa(sh,'67.º Festival Escolar',W/'ITCKRIST.TTF',(38,984),[(0,62),(1024,62)],[(0,123),(1024,123)],traco=.03),(78,20,240),[(10,(255,255,255))]); a=b
    fr=lg(F5,'fr'); r=pol(a,[(0,203),(1024,203),(1024,362),(0,362)]); cy=lambda v:nd.binary_dilation((v[...,2]>215)&(v[...,0]<140)&(v[...,1]>150),iterations=6); a=limpo(F5,r,cy,2,a=a); g_(a,(0,200,1024,366)); L=[]
    fm=nd.binary_dilation((fr[...,2]>205)&(fr[...,0]<150)&(fr[...,1]>150)&r,iterations=1); lb,k=nd.label(fm); bx=sorted([(s_[1].start,i+1,s_) for i,s_ in enumerate(nd.find_objects(lb)) if (lb[s_]==i+1).sum()>900]); print([(b_[0],b_[2][1].stop) for b_ in bx])
    al=[]
    for x0,i,s_ in bx:
        s2=(slice(s_[0].start-6,s_[0].stop+6),slice(s_[1].start-6,s_[1].stop+6)); m=nd.binary_dilation(nd.binary_fill_holes(False|(lb[s2]==i)),iterations=3); al.append((s2,fr[s2][...,:3].copy(),(lb[s2]==i).astype(float)))
    for j,c in enumerate([0,1,2,3,4,5,5,1]):   # F A N F A R R A
        s2,_,m=al[c]; w=m.shape[1]; cx=70+j*126; y0=s2[0].start+(6 if j==6 else -4 if j==7 else 0); mm=np.zeros(sh[:2]); ang={6:-14,7:12}.get(j,0); m_=nd.rotate(m,ang,reshape=False,order=1) if ang else m; x0=cx-w//2; X=slice(max(0,x0),min(1024,x0+w)); mm[y0:y0+m.shape[0],X]=m_[:, X.start-x0:X.start-x0+X.stop-X.start]; cola(a,nd.gaussian_filter(borda(mm,4),.5),(236,250,252)); cola(a,nd.gaussian_filter(mm,.6),(72,212,250))
    return a
def patio():
    o=en(F3); a=o.copy(); sh=a.shape; r=pol(a,[(1048,274),(1108,290),(1108,862),(1048,862)]); t=lambda v:(v[...,3]>150)&((lum(v)<92)|((v[...,2]>v[...,0]*.88)&(lum(v)>140))); a=limpo(F3,r,t,3,a=a); r2=pol(a,[(1160,325),(1232,335),(1232,905),(1160,905)]); t2=lambda v:(v[...,3]>150)&(v[...,1]>v[...,0]*.80)&(v[...,1]>120); a=limpo(F3,r2,t2,3,a=a); g_(a,(1030,240,1250,920)); inc=lambda y:.30*(1015-y)/760
    M=np.zeros(sh[:2]); y=313.
    for c in 'FESTIVAL ESCOLAR':
        if c==' ': y+=20; continue
        w=17 if c!='I' else 9; h=13.6; s_=inc(y); M=np.maximum(M,emquad(sh,c,W/'comicbd.ttf',[(1079-w,y-h-w*s_),(1079+w,y-h+w*s_),(1079+w,y+h+w*s_),(1079-w,y+h-w*s_)],traco=.03)); y+=36
    cola(a,nd.gaussian_filter(borda(M,5),.5),(188,205,222)); luz=np.clip(np.interp(np.arange(sh[0]),(300,420,560),(1,.45,0)),0,1)[:,None,None]; cola(a,M,np.array((140,134,92.))*luz+np.array((62,56,16.))*(1-luz))
    M=np.zeros(sh[:2]); y=352.
    for c in 'SIMULAÇÃO':
        f=ImageFont.truetype(str(W/'CENSCBK.TTF'),200); w=min(24,.5*f.getlength(c)/f.getbbox('H',anchor='ls')[1]*-41*1.02); h=20.5; s_=inc(y); y+=9 if c=='Ã' else 0; M=np.maximum(M,emquad(sh,c,W/'CENSCBK.TTF',[(1196-w,y-h-w*s_),(1196+w,y-h+w*s_),(1196+w,y+h+w*s_),(1196-w,y+h-w*s_)])); y+=60
    cola(a,M,(205,217,218)); return a
if __name__=='__main__':
    import sys; k=sys.argv[1]
    if k=='1': sal(F1,corredor())
    if k=='4': sal(F0,cachorro())
    if k=='2': sal(F5,palco())
    if k=='3': sal(F3,patio())
