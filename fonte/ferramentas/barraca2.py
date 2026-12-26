from barraca import *
from scipy.optimize import minimize
def xf(ox,oy,s,py0=0): return lambda *p:[(ox+x/s,oy+(y-py0)/s) for x,y in p]
def mostra(n,b,s,out): Image.fromarray(np.clip(abre2(n),0,255).astype('uint8')).convert('RGB').crop(b).resize((int((b[2]-b[0])*s),int((b[3]-b[1])*s)),3).save(B/f'ref_nomes/{out}.png')
def abre2(n): return np.array(Image.open(SAI/f'{n}.png').convert('RGBA')).astype(float)
def bil(a,X,Y): return nd.map_coordinates(a,[Y,X],order=1,mode='nearest')
def miniatura(nt,nb,s0,ox0,oy0,viz=(-3,3)):
    """acha escala/posicao da miniatura no cenario grande e aplica nela a mesma alteracao"""
    t=abre(nt); g=abre(nb); d=abre2(nb)-g; lt=lum(t); s1=max(1/s0/2,.5); lg=nd.gaussian_filter(lum(g),s1*.8); Y,X=np.mgrid[0:t.shape[0]:5,0:t.shape[1]:5]
    def c(p,lo=False):
        u=(X-p[1])/p[0]; v=(Y-p[2])/p[0]; ok=(u>0)&(v>0)&(u<g.shape[1]-90)&(v<1220)&(lt[::5,::5]>0); return np.abs(bil(lg,u,v)-lt[::5,::5])[ok].mean() if ok.sum()>2000 else 999
    best=min((minimize(c,(s0+e,ox0+i,oy0+j),method='Nelder-Mead',options=dict(xatol=1e-4,fatol=1e-3,maxiter=400,initial_simplex=[(s0+e,ox0+i,oy0+j),(s0+e+.01,ox0+i,oy0+j),(s0+e,ox0+i+6,oy0+j),(s0+e,ox0+i,oy0+j+6)])) for e in(0,) for i in viz for j in viz),key=lambda r:r.fun)
    s,ox,oy=best.x; print(nt[-34:],'escala %.4f desl %.1f %.1f erro %.2f'%(s,ox,oy,best.fun))
    Y,X=np.mgrid[0:t.shape[0],0:t.shape[1]]; o=t.copy(); U,V=(X-ox)/s,(Y-oy)/s; nb_=abre2(nb)
    m=np.clip(bil(nd.gaussian_filter(nd.grey_dilation(np.abs(d[...,:3]).max(2),(9,9)),2),U,V)/12,0,1)*(lt>0)
    for k in range(3): o[...,k]=o[...,k]*(1-m)+bil(nd.gaussian_filter(nb_[...,k],s1*.45 if s<.9 else 0),U,V)*m
    salva(nt,o)
if __name__=='__main__':
    # prova (icone)
    q=xf(0,0,1)
    n=G+'08_thumbnail__evidence__it0046_iml3.en'
    reg=[q((215,257),(226,257),(226,280),(216,281)),q((235,257),(278,256),(278,281),(236,282)),q((283,256),(324,255),(324,280),(285,281)),q((329,255),(371,254),(371,278),(331,280)),q((375,255),(413,254),(413,276),(377,278)),q((417,255),(438,254),(436,275),(418,276))]
    faz(n,reg,[('N',q((244,259.5),(270,258.5),(270.5,279.5),(244.5,281))),('E',q((291,258),(316,257),(316.5,278.5),(291.5,279.5))),('M',q((335,257),(363,256),(363.5,277.5),(335.5,278.5))),('A',q((380,256),(407,255),(408,276),(380.5,277))),('L',q((419,255.5),(444,254.5),(444,275),(420,276)))],q((0,200),(437,200),(437.5,255),(435,277),(430,330),(0,330)),d=1)
    mostra(n,(200,235,450,300),4,'r1')
    # cena da chuva
    n=G+'04_cutscene__eventcut__bg_evt11_iml3.en'; q=xf(1330,180,3,720); L=[q((332,1362),(432,1300),(465,1420),(350,1487)),q((555,1195),(668,1130),(690,1255),(560,1318)),q((778,1045),(885,985),(908,1100),(795,1160)),q((968,920),(1070,860),(1092,965),(985,1030))]
    inc=lambda Q,f:[tuple(np.mean(Q,0)+(np.array(p)-np.mean(Q,0))*f) for p in Q]
    a=abre(n); sh=a.shape; o=a.copy(); R=np.zeros(sh[:2],bool)
    for Q in L: R|=poli(sh,inc(Q,1.22))
    R|=poli(sh,q((100,1515),(225,1440),(240,1530),(150,1625),(130,1600)))
    t=lambda z:(lum(z)>38)&(lum(z)<112); o=limpa(a,R,t,None,2)
    al=sum(quad(sh,LET[l],Q) for l,Q in zip('NEMA',L)); cola(o,nd.gaussian_filter(al,.6)*.9,(66,66,66)); salva(n,o); mostra(n,(1330,180,1760,520),3,'r2')
    # cena da fuga
    n=G+'04_cutscene__eventcut__bg_evt14_iml3.en'; q=xf(1600,480,2,1740); L=[q((355,1880),(435,1918),(400,2000),(322,1962)),q((487,1952),(570,1990),(540,2085),(462,2045)),q((610,2030),(690,2065),(655,2152),(577,2118)),q((727,2097),(805,2130),(770,2220),(692,2187))]
    a=abre(n); sh=a.shape; R=np.zeros(sh[:2],bool)
    for Q in L: R|=poli(sh,inc(Q,1.12))
    o=preenche(a.copy(),R); al=sum(quad(sh,LET[l],Q) for l,Q in zip('NEMA',L)); f=nd.grey_dilation(al,(7,7))-al
    f=nd.gaussian_filter(f,.8); o[...,:3]+=(f*38+al*8)[...,None]; salva(n,o); mostra(n,(1600,480,2120,800),2,'r3')
    for x in('4','5'): miniatura(G+f'08_thumbnail__destination__thumb0{x}_iml3.en',G+('02_dtcbg__bg000d_iml3.en' if x=='4' else '02_dtcbg__bg000e_iml3.en'),.609,-139,-5.7)
    gal='gui__launcher__2_museum__21_gallery__tex__artview__'
    miniatura(gal+'bg000d_thumb_iml3.en',G+'02_dtcbg__bg000d_iml3.en',.2242,0,0)
    for e in('11','14'): miniatura(gal+f'gs4_eventcut__bg_evt{e}_thumb_iml3.en',G+f'04_cutscene__eventcut__bg_evt{e}_iml3.en',.2242,0,0)
    mostra(gal+'bg000d_thumb_iml3.en',(200,60,400,170),4,'r5'); mostra(G+'08_thumbnail__destination__thumb04_iml3.en',(480,150,960,340),2.5,'r4')
