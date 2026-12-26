# AA4: miniaturas de provas refeitas a mao. Uso: provas4.py 5b 61 64 66 2f 13 35 59 31 47
from thumbs4 import *
CB=W/'CANDARAB.TTF'; CZ=W/'CANDARAZ.TTF'; TQ=(103,201,198); CL=(213,255,252)
def borda_(M,r,s=.7): return nd.gaussian_filter(np.clip(r+.5-nd.distance_transform_edt(M<.5),0,1),s)
def sobe(sh,t,F,X,top,bot,**k): return faixa(sh,t,F,X,top,bot,**k)
def cartaz(n,faz):
    a=en(n); sh=a.shape; f=lg('it005b','fr'); a[300:500]=f[300:500]; c=np.median(a[392:396,150:420,:3].reshape(-1,3),0); teal=np.median(a[442:446,300:420,:3].reshape(-1,3),0); cy=np.median(a[322:330,180:240,:3].reshape(-1,3),0); y,x=np.indices(sh[:2]); print(teal,cy)
    leg=((x>=96)&(x<=114)&(y<=345))|((x>=122)&(x<=146)&(y<=374)&(a[...,0]<120)&(a[...,0]<a[...,1]+2)&(x>123))|((x>=250)&(x<=272)&(y<=334)); z=(y>=332)&(x>=64)&(x<=443)&((y<=417)|((x<210)&(y<=446)))&~leg; z|=(y>=446)&(y<=484)&(x>=64)&(x<=440)
    pan=(x>=82)&(x<=426)&(y<380); a[z&pan,:3]=cy; a[z&~pan,:3]=teal; o=en(n); 
    guarda(a); L=[('Agência',(78,206),[(78,348),(206,358)],[(78,414),(206,404)])]
    if not faz: L+=[('de Talentos',(213,345),[(213,356),(345,350)],[(213,404),(345,390)]),('Wright',(353,430),[(353,352),(430,342)],[(353,388),(430,375)])]
    M=np.max([sobe(sh,t,CB,X,A,B,traco=.012) for t,X,A,B in L],0); cola(a,borda_(M,5),(255,183,15)); cola(a,M,(6,6,6))
    if faz:
        Q=[(212,345),(437,331),(441,398),(216,412)]; P_=regiao(sh,Q)*1.; cola(a,nd.gaussian_filter(nd.binary_dilation(P_>.5,iterations=2)*1.,.6),(22,110,110)); cola(a,nd.gaussian_filter(P_,.5),(255,255,255)); cola(a,sobe(sh,'Wright Faz-Tudo',CB,(222,432),[(222,357),(432,344)],[(222,399),(432,386)]),(88,88,88))
    T='../fontes/fot-seuratpron-m.otf'
    for t,x0,x1,yb in [('Da mágica ao piano -- e até',108,400,460),('a sua defesa! Ligue já!',130,376,479.5)]: cola(a,linha(sh,t,T,(x0,yb),(x1,yb),13.2,0,.03),(0,62,62))
    sal(n,a)
def f5b(): cartaz('it005b',0)
def f61(): cartaz('it0061',1)
def f64():
    n='it0064'; a=en(n); sh=a.shape; j=lg(n,'ja0'); y,x=np.indices(sh[:2]); z=(x>=20)&(x<322)&(y>=84)&(y<188); gab=nd.binary_dilation(np.abs(en(n)-lg(n,'fr')).max(-1)>3,iterations=2)&(x<345); a[79:84,20:310]=j[79:84,20:310]; a[100:180,322:345]=lg(n,'fr')[100:180,322:345]; az=np.median(a[92:96,300:330,:3].reshape(-1,3),0); lim=139; z&=~((x>308)&(np.abs(j-a).max(-1)<4)); a[z&(y<lim),:3]=az; b=z&(y>=lim); a[b]=j[b]; print(az); guarda(a)
    M=np.maximum(linha(sh,'O Show da',CZ,(30,122),(222,122),31,.0,.012),linha(sh,'Tragédia',CZ,(166,164),(324,164),31,0,.012)); cola(a,borda_(M,4.2),(255,240,95)); cola(a,M,(243,62,58)); sal(n,a)
def f66():
    for n in ['it0066','it0071','it0072','it0073']:
        a=en(n); sh=a.shape
        for x0,x1,k in [(205,289,2),(293,381,1)]:
            R=(x0+4,270,x1-3,313) ; f=np.median(a[266:270,x0+8:x1-8,:3].reshape(-1,3),0); a[269:312,x0+1:x1-1,:3]=f; c=(x0+x1)/2-(1 if k==1 else -1)
            M=np.maximum(linha(sh,'Camarim',W/'candara.ttf',(c-33,285),(c+33,285),12.5,0,.02),linha(sh,f'nº {k}',W/'candara.ttf',(c-15,306),(c+15,306),12.5,0,.02)); cola(a,borda_(M,2.2,.5),(255,255,255)); cola(a,M,(48,34,30))
        sal(n,a)
def f2f():
    n='it002f'; a=en(n); sh=a.shape; l,k=nd.label(lum(a)<120); q=nd.find_objects(l); ink=np.zeros(sh[:2],bool)
    for i_,b in enumerate(q):
        if b[0].start>70 and b[0].stop<400 and b[1].start>90 and b[1].stop<385: ink|=l==i_+1
    ink=nd.binary_dilation(ink,iterations=5)
    p=cv2.inpaint(a[...,:3].astype(np.uint8),ink.astype(np.uint8),7,cv2.INPAINT_TELEA).astype(float); a[ink,:3]=nd.gaussian_filter(p,(3,3,0))[ink]; guarda(a)
    A=np.array([143.,352]);  B=np.array([245.,150]); F=W/'ARIALNB.TTF'; M=np.maximum(linha(sh,'Bilhete de',F,(147,355),(248,150),39,.0,.03),linha(sh,'Loteria',F,(204,362),(281,206),39,0,.03)); cola(a,M,(5,4,3)); sal(n,a)
def f13():
    n='it0013'; a=en(n); sh=a.shape; z=(regiao(sh,[(156,163.5),(345,171),(343,188),(144,179)])>.5); a[z,:3]=np.where(lum(a)[z][:,None]<253,255,a[z,:3]); guarda(a); M=emquad(sh,'Wright Advocacia',W/'timesbi.ttf',[(157,166),(296,172),(292.5,181.5),(153,175.5)]); cola(a,nd.gaussian_filter(M,.9)*.8,(60,60,60)); sal(n,a)
def f35():
    n='it0035'; a=en(n); sh=a.shape; g=(a[...,0]-a[...,2]>78)&(regiao(sh,[(255,125),(285,105),(410,165),(385,215)])>.5); g=nd.binary_dilation(g,iterations=4); p=cv2.inpaint(a[...,:3].astype(np.uint8),g.astype(np.uint8),6,cv2.INPAINT_TELEA).astype(float); hi=np.roll(a[...,:3]-nd.gaussian_filter(a[...,:3],(3,3,0)),70,0); a[g,:3]=(nd.gaussian_filter(p,(2,2,0))+hi)[g]; guarda(a)
    t=ab('gs4_itm0025-00'); s=np.s_[238:340,1590:1930]; v=t[s]; c=np.clip(((v[...,0]-v[...,2])-88)/30,0,1); c=np.maximum(c,(lum(v)>150)*1.).astype(np.float32); 
    H=cv2.getPerspectiveTransform(np.float32([(12,25),(330,25),(330,88),(12,88)]),np.float32([(272,119),(396,175),(382,197),(262,142)])); m=np.clip(cv2.warpPerspective(cv2.GaussianBlur(c,(0,0),.9),H,(sh[1],sh[0]),flags=cv2.INTER_LINEAR),0,1); cola(a,np.roll(m,1,0)*.45,(205,190,130)); cola(a,m,(178,146,38)); sal(n,a)
def f59():
    n='it0059'; a=np.array(Image.open(SAI.parent/'base4'/f'{nm(n)}.png').convert('RGBA')).astype(float); sh=a.shape; pap=np.median(a[100:106,100:200,:3].reshape(-1,3),0); T=W/'timesbd.ttf'; k=(26,26,26); f=lambda X,Y:(X*330/595,60+(Y-1194)*330/595)
    def lim(x0,y0,x1,y1): J=np.s_[y0:y1,x0:x1]; a[J][...,:3]=pap
    cx=[(161,107,265,122),(80,117,112,133),(88,140,113,152),(88,155,170,166),(242,140,304,153),(242,178,280,190),(86,216,112,226),(144,216,188,226),(210,216,256,226),(100,251,268,273)]
    for c in cx: lim(*c)
    pt=a[262:267,272:302].copy(); a[262:267,100:270]=np.tile(pt,(1,6,1))[:,:170]
    guarda(a); L=[('Prontuário Médico',160,266,118.5,8.8,k,T),('N.º',85,96,131.5,7,k,W/'arial.ttf'),('ID',90,100,149.5,7.4,k,T),('Nome do paciente',90,168,163.2,6.6,k,T),('Médico',244,280,149.5,7.2,k,T),('Enfermeira',244,298,187.5,7.2,k,T),('IDADE',87,112,224.6,6,k,T),('ALTURA',146,184,224.6,6,k,T),('PESO',213,238,224.6,6,k,T)]
    for t,x0,x1,yb,h,c,F in L: cola(a,linha(sh,t,F,(x0,yb),(x1,yb),h),c)
    cola(a,linha(sh,'Bala alojada perto do coração.',W/'segoepr.ttf',(105,264.5),(262,264.5),8.5),(215,30,30)); sal(n,a)
def f31():
    n='it0031'; o=en(n); r=faz(n,'bg_evt35'); r[462:]=o[462:]; r[:,:89]=o[:,:89]; sal(n,r)
def f47():
    t,f='it0047','bg_evt62'; o,n=en(f),ab(f); d=en(t); H=sift(o,d); ch=np.pad(np.abs(o-n).max(-1)>4,60); m=nd.binary_dilation(nd.binary_closing(ch,iterations=26),iterations=42)[60:-60,60:-60]; r=cobre(d,o,n,H,oc_=False,reg=m,folga=2); l,k=nd.label(lum(d)<48); b=nd.binary_dilation(l==1+np.argmax(nd.sum(l>0,l,range(1,k+1))),iterations=2); r[b]=d[b]; r[...,3]=d[...,3]; sal(t,r)
def f6f():
    # jornal: so o rotulo da foto
    t='it006f'; d=en(t); H=sift(en('bg_evt29'),d); o,n=en('bg_evt29'),ab('bg_evt29'); r=cobre(d,o,n,H,oc_=False); r[...,3]=d[...,3]; sal(t,r)
def f46():
    n='it0046'; a=np.array(Image.open(SAI.parent/'base4'/f'{nm(n)}.png').convert('RGBA')).astype(float); sh=a.shape; de,fr=lg(n,'de'),lg(n,'fr'); o=en(n)
    a[95:127,265:315]=np.where((np.abs(de-o).max(-1)>3)[95:127,265:315][...,None],de[95:127,265:315],a[95:127,265:315])
    df=np.abs(fr-o).max(-1)>3; m=df&caixa(sh,(360,280,440,340)).astype(bool); a[m]=fr[m]
    q=[(233,193),(277,188),(273,211),(231,216)]; z=regiao(sh,q)>.5; g=np.median(a[z&(a[...,0]<90)][:,:3],0); m=nd.binary_dilation((a[...,0]>g[0]+12)&z,iterations=1)&z; a[m,:3]=g; guarda(a); cola(a,linha(sh,'SAL',CB,(238,211.5),(265,208.5),14,.02,0,.05),(243,240,224)); sal(n,a)
if __name__=='__main__':
    for x in sys.argv[1:]: globals()['f'+x]()
