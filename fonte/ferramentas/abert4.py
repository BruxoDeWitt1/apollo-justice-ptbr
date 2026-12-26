import sys; from cen import *
from PIL import ImageFont,ImageDraw
from scipy.interpolate import griddata
def tira(sh,t,font,B,T,K,esp=0,traco=.02,acima=.45):
    """texto ao longo da linha B (base) -> T (topo); K = fracoes do texto nos pontos"""
    f=ImageFont.truetype(font,300); w=int(f.getlength(t))+esp*len(t); c=-f.getbbox('H',anchor='ls')[1]; A=int(c*(1+acima)); D=60
    im=Image.new('L',(w+40,A+D)); d=ImageDraw.Draw(im); x=20
    for ch in t: d.text((x,A),ch,font=f,fill=255,anchor='ls',stroke_width=int(300*traco)); x+=f.getlength(ch)+esp
    s=np.linspace(0,1,60); b=np.stack([np.interp(s,K,[p[i] for p in B]) for i in(0,1)],1); tt=np.stack([np.interp(s,K,[p[i] for p in T]) for i in(0,1)],1)
    P=[];U=[];V=[]
    for h in(-.2,0,.5,1,1+acima): P.append(b+(tt-b)*h); U.append(20+s*w); V.append(np.full(60,A-h*c))
    P=np.concatenate(P); g=np.mgrid[0:sh[0],0:sh[1]]; q=(g[1],g[0]); mx=griddata(P,np.concatenate(U),q,fill_value=-9).astype(np.float32); my=griddata(P,np.concatenate(V),q,fill_value=-9).astype(np.float32)
    a=cv2.GaussianBlur(np.array(im),(0,0),1.2); return cv2.remap(a,mx,my,cv2.INTER_AREA if 0 else cv2.INTER_LINEAR).astype(float)/255
def perc(v):
    q=np.isnan(v); H=[]
    # percentil ao longo do eixo da faixa (sem sair dela)
    m=np.where(q,-1,v); hi=nd.maximum_filter(nd.gaussian_filter(np.where(q,0,v),1)/np.maximum(nd.gaussian_filter((~q).astype(float),1),1e-3)*(~q),footprint=EIXO); return np.where(q,0,hi)
EIXO=np.zeros((61,41),bool)
for i in range(-30,31): EIXO[30+i,int(round(20+i*.55))-1:int(round(20+i*.55))+2]=1
def leva(n,y0=0,ml=9):
    a,b=en('op407_00'),Image.open(SAI/f"{nm('op407_00')}.png").convert('RGBA'); b=np.array(b).astype(float); d=en(n); h=d.shape[:2]
    H=np.eye(3) if a.shape==d.shape else sift(a,d,None); wp=lambda v:cv2.warpPerspective(v[...,:3].astype(np.float32),H.astype(float),(h[1],h[0]),flags=cv2.INTER_AREA)
    A,B=wp(a),wp(b); q=np.abs(A-B).max(-1)>.5; q[:y0]=0; z=nd.binary_dilation(q,iterations=6)&(A.max(-1)>0)
    for _ in range(4):
        C=[np.polyfit(lum(A)[z],d[...,i][z],1) for i in range(3)]; er=np.max([np.abs(np.polyval(C[i],lum(A))-d[...,i]) for i in range(3)],0); z=q&(er<12)&(A.max(-1)>0)
    ok=nd.binary_erosion(er<ml,iterations=1)|(nd.uniform_filter((er<ml).astype(float),7)>.85); w=nd.gaussian_filter((q&ok).astype(float),.7)*ok; print(n,C,q.sum(),(q&ok).sum())
    for i in range(3): d[...,i]+=C[i][0]*(lum(B)-lum(A))*w
    sal(n,d)
def faixa_op():
    n='op407_00'; s=np.s_[0:470,860:1290]; L=[lg(n,l)[s][...,:3] for l in('en','fr','de')]; fr=L[1]
    mx=np.max(L,0); df=np.max(L,0)-np.min(L,0); pg=np.array([(936,0),(938,28),(972,121),(1002,194),(1036,258),(1068,312),(1100,364),(1130,404),(1190,470),(1235,408),(1185,268),(1150,185),(1115,85),(1092,0)])-[860,0]
    PG=np.zeros(mx.shape[:2],np.uint8); cv2.fillPoly(PG,[pg.astype(np.int32)],1); txt=nd.binary_dilation(df.max(-1)>5,iterations=5)&(PG>0)
    yy,xx=np.mgrid[0:mx.shape[0],0:mx.shape[1]]; u,v_=(xx-215)/215,(yy-235)/235; T=np.stack([u**a*v_**b for a in range(6) for b in range(6-a)],-1); g=PG>0; g2=nd.binary_erosion(g,iterations=2); ok=g2&(df.max(-1)<=5); pl=mx.copy()
    for _ in range(8):
        C=[np.linalg.lstsq(T[ok],mx[...,i][ok],rcond=None)[0] for i in range(3)]; ft=np.stack([T@c for c in C],-1); e=lum(mx)-lum(ft); ok=g2&(np.abs(e+.5)<3.2)
    print('ajuste',np.std(e[ok]),ok.sum(),g2.sum()); w=nd.gaussian_filter((nd.binary_dilation(txt&g,iterations=1)&g).astype(float),1.5)[...,None]; pl=mx*(1-w)+ft*w
    N=np.zeros(pl.shape); D=np.zeros(pl.shape[:2])
    for v in L:
        q=nd.binary_erosion((lum(pl)-lum(v)>9)&txt,iterations=3); N+=q[...,None]*(v/pl); D+=q
    ra=np.stack([nd.gaussian_filter(N[...,i],16) for i in range(3)],-1)/np.maximum(nd.gaussian_filter(D,16),1e-5)[...,None]
    F=str(W/'MAIAN.TTF'); sh=pl.shape[:2]; k=lambda P:[(x-860,y) for x,y in P]
    a=tira(sh,'SHOW',F,k([(905,-150),(940,-20),(971,80),(1006,166)]),k([(1040,-150),(1055,-30),(1078,45),(1102,116)]),[0,.5,.76,1],6)
    b=tira(sh,'MÁGICA',F,k([(1061,284),(1087,330),(1125,392),(1162,449)]),k([(1141,226),(1165,283),(1187,325),(1221,378)]),[0,.32,.66,1],2)
    a=np.maximum(a,b)[...,None]; r=pl*(1-a)+pl*ra*a
    yy,xx=np.mgrid[0:sh[0],0:sh[1]]; X=xx+860; de=nd.gaussian_filter(((yy>140)&(yy<258)&(yy<227+(X-1061)*-.2+30)&(((X-1006)*.5+(yy-166))>-6)&(a[...,0]<.02)&(X>1006)&~((X<1022)&(yy<172))).astype(float),1.2)[...,None]
    r=r*(1-de)+fr*de
    o=en(n); o[s][...,:3]=np.where(txt[...,None]|(a>.01)|(de>.01)|nd.binary_dilation(df.max(-1)>4,iterations=2)[...,None],r,L[0]); sal(n,o)
if 'op' in sys.argv: faixa_op()
if 'op' in sys.argv: leva('bgop407_21'); leva('op407_022',139,34)
