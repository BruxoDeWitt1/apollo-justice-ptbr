# AA5: letreiro do Espetaculo Bucaneiro (cena, prova, cenario) a partir do arranjo frances
from cen import *
EV='event2_15_0'; IT_='item2_19_0'; VA='gs5_bg0202_02_va00_bm_nomip'; FT=W/'TCCEB.TTF'
def letreiro():
    o=lg(EV,'fr'); a=o.copy(); sh=a.shape; sat=o[...,:3].max(-1)-o[...,:3].min(-1)
    r=pol(a,[(262,490),(1505,338),(1548,476),(1400,512),(1260,530),(300,640)])
    e1=pol(a,[(1240,347),(1252,346),(1258,358),(1264,361),(1275,366),(1282,380),(1280,395),(1273,403),(1283,430),(1284,449),(1278,450),(1268,442),(1263,436),(1262,425),(1259,408),(1250,411),(1248,420),(1243,415),(1240,405),(1242,397),(1254,392),(1250,375),(1245,367),(1237,360),(1236,352)])
    e2=pol(a,[(1261,483),(1266,483),(1279,492),(1261,512),(1259,500),(1262,490)])
    ink=(sat>22)|(lum(o)<190); m=r&nd.binary_dilation(ink&r,iterations=4); m|=pol(a,[(1230,338),(1290,338),(1292,460),(1285,520),(1250,520)])
    P2=pol(a,[(1365,505),(1480,462),(1690,398),(1705,384),(1765,378),(1805,415),(1885,585),(1700,612),(1440,665)]); pk=(o[...,0]>170)&(o[...,1]<175)&(o[...,2]>95)&(sat>14)&(o[...,2]>o[...,1]+8); m2=P2&nd.binary_dilation(pk&P2,iterations=5); m|=m2
    a=preenche(a,m); guarda(a)
    # chapeu: silhueta cheia sem as letras amarelas
    hp=pol(a,[(985,655),(1100,640),(1215,575),(1385,535),(1425,620),(1240,700),(1030,790),(985,730)]); am=hp&(o[...,1]>o[...,2]*1.12)&(o[...,1]>95)&(o[...,0]>200); cor_=np.median(o[hp&(o[...,1]<90)&(o[...,0]>215)][:,:3],0); print(cor_); a[nd.binary_dilation(am,iterations=3)&hp&(o[...,0]>190)&((o[...,1]<235)),:3]=cor_
    # sombra da tabua (branco escurece para a direita)
    luz=np.clip(np.interp(np.arange(sh[1]),(300,1100,1850),(1.0,.985,.93)),0,1)[None,:,None]
    M=emquad(sh,'ESPETÁCULO BUCANEIRO DA',FT,[(290,520),(1492,364),(1519,466),(315,606)],esp=.022)
    dx,dy=-492,62; t=lambda k:nd.gaussian_filter(nd.shift(k.astype(float),(dy,dx),order=0),.5)[...,None]; q=np.roll(o,(dy,dx),(0,1)); w=t(e2); a[...,:3]=a[...,:3]*(1-w)+q[...,:3]*w
    cola(a,nd.gaussian_filter(borda(M,10),.6),np.array((221,206,84.))*luz); cola(a,M,np.array((124,130,232.))*luz); w=t(e1); a[...,:3]=a[...,:3]*(1-w)+q[...,:3]*w
    M=emquad(sh,'CAPITÃ',FT,[(1005,686),(1378,562),(1400,622),(1030,752)],esp=.03); cola(a,nd.gaussian_filter(borda(M,12),.6),cor_); cola(a,M,np.array((254,196,84.))*luz)
    M=emquad(sh,'ORLA',FT,[(1420,530),(1738,428),(1790,540),(1462,628)],esp=.035); cola(a,nd.gaussian_filter(borda(M,13),.6),np.array((232,68,124.))*luz); cola(a,M,np.array((243,104,190.))*luz)
    return a
if __name__=='__main__':
    import sys; k=sys.argv[1]
    if k=='1': sal(EV,letreiro())
    else:
        o,c,n=lg(EV,'fr'),cl(EV),ab(EV)
        for N in (IT_,VA):
            if N==VA:
                q=(lum(c)>200)&(np.ptp(c[...,:3],-1)<14)&(c[...,3]>200); L=np.array([np.median(lum(c)[:,x][q[:,x]]) if q[:,x].sum()>20 else np.nan for x in range(c.shape[1])]); i=np.flatnonzero(~np.isnan(L)); L=nd.gaussian_filter1d(np.interp(np.arange(len(L)),i,L[i]),15); k_=(254/L)[None,:,None]; o,n=[np.concatenate([np.clip(z[...,:3]*k_,0,255),z[...,3:]],2) for z in (o,n)]
            f=lg(N,'fr'); H=sift(o,f,(200,200,1950,960)); salva(nm(N),cobre(f,o,n,H,oc_=False))
    if k=='2':
        P1='dtc_move_pic10'; f=lg(P1,'fr'); o,n=lg(VA,'fr'),ab(VA); H=acha(o,f,(520,95,890,370),(410,440,512,512),np.arange(.17,.24,.0025),'aspecto'); salva(nm(P1),cobre(f,o,n,H,oc_=False,folga=1))
