# AA6: gritos (bigfont), "All Rise"/"Day" (court_in) e tiras Depoimento/Acareacao do tribunal de Khura'in, com as letras originais do jogo
import os,sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
from pinta import *
LG=B/'ref_nomes/lang'; CI='gui__gs6__1_ig__16_court_in__tex__court_in_iml4.en'
SRC={'en':P/(CI+'.png'),'de':LG/'court_in_de.png','fr':LG/'court_in_fr.png'}; IM={k:np.array(Image.open(v).convert('RGBA')).astype(float) for k,v in SRC.items()}
# letra: (imagem, caixas, linha de base, altura de x)
CAL={'P':('fr',[(19,24,129,163)],163,97),'r':('fr',[(124,66,207,163)],163,97),'e':('fr',[(202,66,275,164)],163,97),'n':('fr',[(277,66,387,163)],163,97),'p':('fr',[(601,66,703,201)],163,97),'l':('fr',[(699,10,743,162)],163,97),'a':('fr',[(751,66,853,163)],163,97),'c':('fr',[(854,67,927,163)],163,97),
 'o':('de',[(268,252,323,313)],312,61),'s':('de',[(445,251,491,313)],312,61),'T':('de',[(668,225,754,313)],312,61),'S':('de',[(25,47,99,147)],147,70),'i':('de',[(107,52,133,71),(100,76,132,147)],147,70),'t':('de',[(947,60,999,147)],147,70),'u':('de',[(237,76,313,147)],147,70),
 'A':('en',[(153,38,304,186)],186,112),'D':('en',[(285,683,369,769)],769,62),"'":('fr',[(231,226,252,241)],296,50)}
SAN={'P':('fr',[(20,360,112,482)],482,88),'r':('fr',[(126,394,178,482)],482,88),'e':('fr',[(183,393,266,485)],482,88),'p':('fr',[(614,394,697,519)],482,88),'l':('fr',[(714,360,732,482)],482,88),'a':('fr',[(748,394,825,484)],482,88),
 'o':('de',[(633,410,700,479)],477,67),'s':('de',[(441,578,488,637)],635,57),'T':('de',[(625,555,691,635)],635,57),'t':('de',[(944,393,991,478)],477,67),'A':('en',[(158,366,310,521)],521,112),'i':('en',[(620,366,651,395),(622,408,649,521)],521,112),'D':('en',[(12,682,98,783)],783,73),"'":('fr',[(197,556,214,568)],612,40)}
X=200 # altura de x na biblioteca; canvas 900 de altura, base em 600
def glifo(L,c):
    k,cx,b,xh=L[c]; a=IM[k]; ink=np.clip((a[...,3]/255)*(1-(a[...,:3].max(-1)-24)/190),0,1); x0=min(q[0] for q in cx); x1=max(q[2] for q in cx); y0=min(q[1] for q in cx); y1=max(q[3] for q in cx)
    core=np.zeros(ink.shape,bool)
    for q in cx: core[q[1]:q[3],q[0]:q[2]]|=ink[q[1]:q[3],q[0]:q[2]]>.55
    lb,n=nd.label(core); 
    if len(cx)==1: # so o componente principal
        s=nd.sum(core,lb,range(1,n+1)); core=lb==1+int(np.argmax(s))
    m=ink*nd.binary_dilation(core,iterations=2); z=X/xh; g=Image.fromarray((m[y0-3:y1+3,x0-3:x1+3]*255).astype('uint8')); g=g.resize((int(g.width*z),int(g.height*z)),Image.BICUBIC); g=np.clip((nd.gaussian_filter(np.array(g)/255.,z*.45)-.5)*3+.5,0,1)
    o=np.zeros((900,g.shape[1])); Y=int(600-(b-y0+3)*z); o[max(0,Y):Y+g.shape[0]]=g[max(0,-Y):][:900-max(0,Y)]; return o
def junta(a,b,dx): # b deslocado dx em relacao a a
    w=max(a.shape[1],b.shape[1]+dx); o=np.zeros((900,w)); o[:,:a.shape[1]]=a; o[:,dx:dx+b.shape[1]]=np.maximum(o[:,dx:dx+b.shape[1]],b); return o
def biblio(L,cal):
    G={c:glifo(L,c) for c in L}
    if cal: G['d']=junta(G['o'],G['l'],int(G['o'].shape[1]-G['l'].shape[1]*.62)); G['b']=junta(G['l'],G['o'],int(G['l'].shape[1]*.52)); G['h']=junta(G['l'],G['n'],int(G['l'].shape[1]*.42)); n=G['n']; G['m']=junta(n,n,int(n.shape[1]*.56))
    else:
        p=G['p']; r=p[600-X:600+90][::-1,::-1]; h=r.shape[0]; d=np.zeros_like(p); d[600-h+3:603]=r; G['d']=d; b=np.zeros_like(p); b[600-h+3:603]=p[600-X:600+90][::-1]; G['b']=b
    w=lambda g:g.shape[1]
    ac=G.pop("'"); ys,xs=np.nonzero(ac>.3); ac=ac[ys.min():ys.max()+1]; 
    for c,q in(('é','e'),('á','a')):
        g=G[q].copy(); x=max(0,int(w(g)*.5-w(ac)*.35)); y=600-X-ac.shape[0]-22; e=min(w(g),x+w(ac)); g[y:y+ac.shape[0],x:e]=np.maximum(g[y:y+ac.shape[0],x:e],ac[:,:e-x]); G[c]=g
    g=G['a'].copy(); W_=w(g); t=Image.new('L',(W_*2,600)); dr=ImageDraw.Draw(t); xs=np.linspace(-1,1,60); esp=30 if cal else 22; cy=(600-X-52)*1.
    for x in xs: cx=W_/2+x*W_*.36; y=cy+np.sin(x*np.pi)*-14-x*(8 if cal else 0); e=esp*(1-.45*abs(x)**3)/2; dr.ellipse([cx-e*.8,y-e,cx+e*.8,y+e],fill=255)
    g[:600]=np.maximum(g[:600],np.array(t)[:,:W_]/255.); G['ã']=g
    c=G.get('c')
    if c is not None: g=c.copy(); t=Image.new('L',(w(c),900)); dr=ImageDraw.Draw(t); x=w(c)*.5; dr.line([(x+4,590),(x-10,628)],fill=255,width=18); dr.line([(x-10,626),(x+22,644),(x+14,668),(x-26,682)],fill=255,width=20,joint='curve'); G['ç']=np.maximum(g,nd.gaussian_filter(np.array(t)/255.,2)) 
    return G
GC,GS=biblio(CAL,1),biblio(SAN,0)
def palavra(G,t,esp,vao):
    P_=[]; x=0
    for c in t:
        if c==' ': x+=vao; continue
        g=G[c]; cs=np.flatnonzero(g.max(0)>.3); g=g[:,cs[0]:cs[-1]+1]; P_.append((x,g)); x+=g.shape[1]+esp
    o=np.zeros((900,x-esp))
    for x,g in P_: o[:,x:x+g.shape[1]]=np.maximum(o[:,x:x+g.shape[1]],g)
    return o
def poe(sh,m,x0,x1,base,xh):
    """palavra centrada em x0..x1, base na linha, altura de x xh (reduz se nao couber)"""
    k=xh/X; kx=min(k,(x1-x0)/m.shape[1]); k=max(kx,k*.86) if kx<k else k; g=Image.fromarray((m*255).astype('uint8')).resize((int(m.shape[1]*kx),int(900*k)),Image.LANCZOS); g=np.array(g)/255.; o=np.zeros(sh[:2]); X0=int((x0+x1-g.shape[1])/2); Y0=int(round(base-600*k))
    y0=max(0,Y0); y1=min(sh[0],Y0+g.shape[0]); o[y0:y1,X0:X0+g.shape[1]]=g[y0-Y0:y1-Y0]; print('escala x %.2f de %.2f'%(kx,xh/X)); return o
def corte():
    a=abre(CI)
    for (y0,y1,xa,xb),t,G,(x0,x1,b,xh),(esp,vao),halo,r in [((0,206,0,1024),'Todos de pé',GC,(25,1000,160,92),(4,120),(230,230,230),9),((206,304,0,1024),'A sessão está aberta',GC,(14,998,286,45),(20,200),(230,230,230),8),((345,543,0,1024),'Todos de pé',GS,(25,1000,490,96),(26,110),(255,255,255),10),((543,622,0,912),'A sessão está aberta',GS,(14,898,601,35),(42,170),(255,255,255),8),
        ((666,812,0,270),'Dia',GS,(25,245,783,75),(28,0),(255,255,255),9),((666,812,274,520),'Dia',GC,(292,500,776,66),(8,0),(230,230,230),8)]:
        a[y0:y1,xa:xb]=0; m=poe(a.shape,palavra(G,t,esp,vao),x0,x1,b,xh); D=nd.distance_transform_edt(m<.5); h=np.clip(r+.5-D,0,1)*(np.arange(a.shape[0])[:,None]<y1-1)*(np.arange(a.shape[0])[:,None]>y0); R=(slice(y0,y1),slice(xa,xb)); al=m[R][...,None]; a[R]=np.concatenate([np.array(halo)*(1-al)+24*al,np.maximum(h,m)[R][...,None]*255],2)
    salva(CI,a)
def tiras():
    for n,t in (('4','Depoimento'),('5','Acareação')):
        f=f'art__gs6__obj__etc__etc01{n}__model__textures__gs6_etc01{n}_1_bm_hq_nomip_eng_iml4'; a=abre(f); q=a[300:].copy(); ys,xs=np.nonzero(q[...,3]>200); L=lum(q); ink=(q[...,3]>200)&(L>150); print(f[-30:],'tinta',np.flatnonzero(ink.any(1))[[0,-1]]+300,np.flatnonzero(ink.any(0))[[0,-1]]); cor=q[ink][:,:3]; bri=np.median(cor,0); som=(q[...,3]>40)&(L<90); cs=np.median(q[som][:,:3],0) if som.any() else (20,25,40)
        yy=np.flatnonzero(ink.any(1)); a[300:]=0; m=poe(a.shape,palavra(GC,t,8,0),35,494,406,30); rng=np.random.RandomState(3); tex=nd.gaussian_filter(rng.rand(*m.shape),2.2); tex=(tex-tex.mean())/tex.std(); g=nd.gaussian_filter(m,3.2)*1.5; g=np.clip(np.maximum(g,nd.gaussian_filter(np.roll(m,1,0),1.2)),0,.95)
        c=np.clip(bri+tex[...,None]*np.std(lum(cor[:,None,:]))*.7,0,255); al=m[...,None]; o=np.concatenate([cs*(1-al)+c*al,np.maximum(g,m)[...,None]*255],2); a[300:]=o[300:]; salva(f,a)
def gritos():
    N='gui__gs6__1_ig__14_bigfont__tex__bigfont0%d_iml4.en.png'; O='gui__gs5__1_ig__12_cutin__tex__bigfont0%d_iml4.en.png'
    Image.open(SAI/(O%0)).save(SAI/(N%0)); a=Image.open(P/(N%1)).convert('RGBA'); b=Image.open(SAI/(O%1)).convert('RGBA'); o0=np.array(Image.open(P/(O%1)).convert('RGBA'))[1792:]; g0=np.array(a)[1792:]; print('diferenca abaixo do balao',np.abs(o0.astype(int)-g0).max())
    a.paste(b.crop((0,1792,4096,4096)),(0,1792)); a.save(SAI/(N%1))
if __name__=='__main__':
    for f in sys.argv[1:] or ('gritos','corte','tiras'): globals()[f]()
