# AA4: raio-X (cartas e bilhetes de loteria) + camadas de pontos. Uso: xray4.py 05|09|e73|e74|06|07|08|0a
from cartas4 import *
from PIL import Image
CX={'05':('x05_05',689,305,106,T33,(660,240,1450,843)),'e73':('bg_evt73',682,372.5,106.8,T33,(655,305,1446,910)),
    '09':('x09_05',689,348,105.6,T34,(660,240,1442,843)),'e74':('bg_evt74',682,416,106.8,T34,(655,305,1436,910))}
def base(n,reg,a,o):
    escuro(a,n,reg,claro=False); limpa_pintas(a,o,'63') if 0 else None; return a
def tinta(a,o,M,R,s=30):
    """escurece o fundo limpo com a mesma forca (variavel de ponto a ponto) das letras originais"""
    b=np.maximum(lum(a),1); f=np.clip(1-lum(o)/b,0,1); k=(f>.3)&R; w=nd.binary_erosion(k).astype(float)*f; w=w*w+1e-9
    A=nd.gaussian_filter(w*f,(s*.6,s))/nd.gaussian_filter(w,(s*.6,s)); A=np.clip(A,.3,.95); A[~np.isfinite(A)]=.6
    a[...,:3]*=(1-M*A)[...,None]; return a
def carta(k):
    n,x,y,dy,T,box=CX[k]; o=en(n); a=en(n); R=regiao(a.shape,box); base(n,box,a,o)
    M=pagina(a.shape,[(t,x,y+i*dy) for i,t in enumerate(T)],42,lim=1428)*R; guarda(a); tinta(a,o,M,R); sal(n,a)
IMP=W/'impact.ttf'; ROC=W/'ROCK.TTF'
LO={'06':('x06_05',(872,406),(1154,361),(811,802),(1377,708),'GRANDE PRÊMIO!',47),'07':('x07_05',(918,382),(1207,404),(766,737),(1322,790),'TENTE OUTRA VEZ!',44),
    '08':('x08_05',(942,333),(1228,378),(814,694),(1263,772),'VOCÊ PERDEU!',50)}
def ret(A,B,h,p=14):
    A,B=np.array(A,float),np.array(B,float); e=(B-A)/np.hypot(*(B-A)); u=np.array([e[1],-e[0]]); return [tuple(A-e*p-u*p*1.1),tuple(B+e*p-u*p*1.1),tuple(B+e*p+u*(h+p)),tuple(A-e*p+u*(h+p))]
def bilhete(k):
    n,A,B,C_,D,T,alt=LO[k]; o=en(n); a=en(n); sh=a.shape; r1,r2=ret(A,B,74),ret(C_,D,54,9 if k=='06' else 18); pn=np.zeros(sh[:2],bool); pn[253:814,668:1440]=1; R1,R2=regiao(sh,r1)&pn,regiao(sh,r2)&pn; R=R1|R2; Y=np.s_[230:850,630:1470]
    for reg in(R1,R2):
        m=nd.binary_dilation((lum(a)<175)&reg,iterations=5); v=~m&(lum(a)>186); w=nd.gaussian_filter(v*1.,(1.2,40)); f=np.stack([nd.gaussian_filter(np.where(v,a[...,c],0.),(1.2,40))/np.maximum(w,1e-6) for c in range(3)],-1); a[m,:3]=f[m]
    x=(np.array(A)+B)/2; e=np.array(B,float)-A; L=np.hypot(*e); e/=L; q=L*.94/2
    M1=linha(sh,'LOTERIA',IMP,tuple(x-e*q),tuple(x+e*q),70,.02,0)
    x=(np.array(C_)+D)/2; e=np.array(D,float)-C_; L=np.hypot(*e); e/=L; q=min(L/2*1.02,290); q=q if k!='08' else 236
    M2=linha(sh,T,ROC,tuple(x-e*q),tuple(x+e*q),alt,.03,.012)
    guarda(a); b=np.maximum(lum(a),1); f=np.clip(1-lum(o)/b,0,1); w=((f>.45)&R)*1.+1e-9; A_=nd.gaussian_filter(w*f,(1,70))/nd.gaussian_filter(w,(1,70)); A_=np.where(nd.gaussian_filter(w,(1,70))>1e-4,A_,.72)
    a[...,:3]*=(1-np.maximum(M1,M2)*A_)[...,None]; sal(n,a)
if __name__=='__main__':
    k=sys.argv[1]
    if k in CX: carta(k)
    else: bilhete(k)
