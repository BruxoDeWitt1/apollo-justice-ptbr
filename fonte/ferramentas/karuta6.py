# AA6: cartas do enigma. Verdadeira: I G O R / 4 T O ; falsa: T R I G / O O 4
from docs6 import *
import sys
from scipy.optimize import least_squares
SL={1:[(236,168),(493,180),(473,583),(215,571)],2:[(632,228),(885,189),(952,582),(699,621)],3:[(1111,205),(1367,213),(1354,614),(1098,606)],4:[(1557,153),(1811,130),(1847,531),(1592,554)],5:[(326,699),(579,682),(609,1079),(353,1099)],6:[(794,706),(1048,715),(1035,1118),(780,1109)],7:[(1158,715),(1413,706),(1428,1108),(1172,1116)],8:[(1658,630),(1914,630),(1914,1033),(1658,1033)]}
CARTA={'I':('I','h!'),'G':('G','ulosa'),'Obj':('O','bjetos'),'R':('R','etrô'),'4':(None,'(quatro)'),'T':(None,'radição'),'Olf':('O','lfato')}
VERD={1:'I',2:'G',3:'Obj',4:'R',5:'4',6:'T',7:'Olf'}
def base_(q): q=np.array(q,float); e=q[1]-q[0]; e/=np.hypot(*e); d=q[3]-q[0]; d/=np.hypot(*d); return q[0],e,d
def carta(a,s,c):
    O,e,d=base_(SL[s]); pt=lambda u,v:tuple(O+e*u+d*v); L_,w=CARTA[c]; sh=a.shape; ini=a.copy()
    r=poli(sh,[pt(109,44),pt(252,44),pt(252,101),pt(150,101),pt(109,98)]); t=np.linspace(0,2*np.pi,40); cir=lambda R_:poli(sh,[pt(59.5+R_*np.cos(x),60+R_*np.sin(x)) for x in t]); r&=~cir(51)
    m=r&((nd.grey_closing(lum(a),(17,17))-lum(a))>18); cor=np.median(a[m][:,:3][lum(a)[m]<=np.percentile(lum(a)[m],45)],0); a=apaga(a,r,k=17,t=12,d=2)
    p,q=pt(115,83),pt(248,83); esc(a,w,*p,*q,33 if w!='h!' else 36,INK,cor,traco=.012)
    if L_:
        ci=cir(43); q_=a[ci]; l=lum(q_[None])[0]; cl=np.median(q_[l>=np.percentile(l,88)][:,:3],0); a=apaga(a,ci,k=41,t=16,d=3,claro=True)
        F_=W/'segoeprb.ttf'; m,_,_=flat(L_,F_,.02); h=54; w_=m.width*h/m.height; k=min(1,66/w_); w_*=k; h*=k; al=quad(sh,m,[pt(59.5-w_/2,60-h/2),pt(59.5+w_/2,60-h/2),pt(59.5+w_/2,60+h/2),pt(59.5-w_/2,60+h/2)]); cola(a,al,cl)
    return a
def verd():
    n='event3_07_0'; a=carrega(n)
    for s,c in VERD.items(): a=carta(a,s,c)
    sg(n,a); return a
def passos():
    ordem=[(2,'G'),(7,'Olf'),(3,'Obj'),(6,'T'),(4,'R'),(1,'I'),(5,'4')]
    for i in range(13+int(sys.argv[2]),26,6):
        n=f'event3_{i}_0'; a=carrega(n); k=(i-13+1)//2; post=ordem[:k]
        for s,c in post: a=carta(a,s,c)
        if (i-13)%2==0: a=carta(a,8,ordem[(i-13)//2][1])
        sg(n,a)
def esp(p,k=.792,o=(439.5,273)): return (o[0]+(p[0]-236)*k,o[1]+(p[1]-168)*k)
def cresce(q,g): O,e,d=base_(q); q=np.array(q,float); return [tuple(q[0]-e*g-d*g),tuple(q[1]+e*g-d*g),tuple(q[2]+e*g+d*g),tuple(q[3]-e*g+d*g)]
FALSA={1:'T',2:'R',3:'I',4:'G',5:'Obj',6:'Olf',7:'4'}
def poe_carta(dst,fonte,qs,qd,ss=3,luz=None):
    """leva a carta do quadrilatero qs (fonte) para qd (dst)"""
    H=homog(qs,qd); y0,y1=int(min(p[1] for p in qd))-2,int(max(p[1] for p in qd))+3; x0,x1=int(min(p[0] for p in qd))-2,int(max(p[0] for p in qd))+3; Y,X=np.mgrid[y0:y1,x0:x1].astype(float); ac=np.zeros(X.shape+(3,)); al=np.zeros(X.shape)
    qp=np.array(qd,float)
    for i in range(ss):
        for j in range(ss):
            x,y=X+(j+.5)/ss-.5,Y+(i+.5)/ss-.5; z=H[2,0]*x+H[2,1]*y+1; u,v=(H[0,0]*x+H[0,1]*y+H[0,2])/z,(H[1,0]*x+H[1,1]*y+H[1,2])/z; ins=np.ones(X.shape,bool)
            for k in range(4): p,q=qp[k],qp[(k+1)%4]; ins&=((q[0]-p[0])*(y-p[1])-(q[1]-p[1])*(x-p[0]))>=0
            for c in range(3): ac[...,c]+=nd.map_coordinates(fonte[...,c],[v,u],order=1,mode='nearest')*ins
            al+=ins
    ac/=np.maximum(al,1)[...,None]; al=(al/ss/ss)[...,None]; ac=ac*luz if luz is not None else ac; V=dst[y0:y1,x0:x1]; V[...,:3]=V[...,:3]*(1-al)+ac*al
def falsa(v):
    n='event3_06_0'; a=carrega(n); inv={c:s for s,c in VERD.items()}; vv=nd.gaussian_filter(v,(.5,.5,0))
    for s,c in FALSA.items(): poe_carta(a,vv,cresce(SL[inv[c]],9),[esp(p) for p in cresce(SL[s],9)])
    sg(n,a); return a
def minia(it_,ev,cx_):
    e0=carrega(ev); e1=np.array(Image.open(SAI/f'{nome(ev)}.png').convert('RGBA')).astype(float); it=carrega(it_); L=nd.gaussian_filter(lum(it),1.2); E=nd.gaussian_filter(lum(e0),4); Y,X=np.mgrid[125:388:2,50:466:2]; y=(Y-256)/150; x=(X-258)/220
    f=lambda p:(p[0]+p[1]*x+p[2]*y+p[3]*x*y+p[4]*x*x+p[5]*y*y,p[6]+p[7]*x+p[8]*y+p[9]*x*x+p[10]*y*y+p[11]*x*y)
    res=lambda p:np.clip(nd.map_coordinates(E,f(p)[::-1],order=1,mode='nearest')*p[12]+p[13]-L[Y,X],-60,60).ravel()
    s=least_squares(res,cx_+[1,0],x_scale=[100,100,100,30,30,30,100,30,100,30,30,30,.1,5],diff_step=1e-3); print(it_,np.abs(s.fun).mean(),np.round(s.x,1).tolist())
    Y,X=np.mgrid[:512,:512].astype(float); n=4; new=np.zeros((512,512,3)); dd=np.zeros((512,512)); D=(np.abs(e1-e0)[...,:3].max(-1)>8).astype(float)
    for a_ in range(n):
        for b_ in range(n):
            y=(Y+(a_+.5)/n-.5-256)/150; x=(X+(b_+.5)/n-.5-258)/220; u,v=f(s.x)
            for c in range(3): new[...,c]+=nd.map_coordinates(e1[...,c],[v,u],order=1,mode='nearest')/n/n
            dd+=nd.map_coordinates(D,[v,u],order=1)/n/n
    m=np.clip(nd.gaussian_filter(nd.binary_dilation(dd>.05,iterations=1).astype(float),.7),0,1)[...,None]*(it[...,3:]>250); it[...,:3]=it[...,:3]*(1-m)+np.clip(new*s.x[12]+s.x[13],0,255)*m; sg(it_,it)
if __name__=='__main__':
    import sys
    if sys.argv[1]=='passos': passos()
    else:
        v=verd() if sys.argv[1]=='tudo' else np.array(Image.open(SAI/f'{nome("event3_07_0")}.png').convert('RGBA')).astype(float); falsa(v); from multiprocessing import Process
        # ponto inicial: centro e escala medidos nas reguas
        minia('item3_07_1','event3_07_0',[1031,898,0,0,0,0,629,0,618,0,0,0]); minia('item3_07_0','event3_06_0',[1069,711,0,0,0,0,638,0,489,0,0,0])
