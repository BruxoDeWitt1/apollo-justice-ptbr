# AA6: letreiro TEATRO PENROSE (bg0111_02 e cena de escolha)
from fundo7 import *; import sys
from poster6 import rec
def cores(sh,t,ft,Q,cs,esp=0,traco=0):
    M=emquad(sh,t,ft,Q,esp,traco); m,(a0,b0,a1,b1)=cartao(t,ft,esp,traco); H=homog([(0,0),(1,0),(1,1),(0,1)],Q); Y,X=np.mgrid[:sh[0],:sh[1]]; z=H[2,0]*X+H[2,1]*Y+1; u=(H[0,0]*X+H[0,1]*Y+H[0,2])/z; f=ImageFont.truetype(str(ft),200); lim=np.cumsum([f.getlength(c)+esp*200 for c in t]); lim/=lim[-1]; i=np.clip(np.searchsorted(lim,u.ravel()).reshape(u.shape),0,len(t)-1); return M,np.array(cs,float)[i]
def troca(d,o,t,H,ganho=None):
    """poe a arte t (alinhada por H, igual a o fora do texto) na cena; ganho robusto medido no objeto todo"""
    sh=(d.shape[1],d.shape[0]); k=np.sqrt(abs(np.linalg.det(H[:2,:2]))); w=lambda v:cv2.warpPerspective(cv2.GaussianBlur(v.astype(np.float32),(0,0),max(.05,.4*(1/k-1))),H,sh,flags=cv2.INTER_CUBIC)[...,:3]
    O,T_=w(o),w(t); ch=(np.abs(o-t).max(-1)>4).astype(np.float32); r=cv2.warpPerspective(cv2.GaussianBlur(ch,(0,0),1/k),H,sh)>.06; v=nd.binary_erosion(cv2.warpPerspective((o[...,3]>200).astype(np.float32),H,sh)>.95,iterations=2); viz=v&~r&nd.binary_dilation(r,iterations=14)
    G=[]
    for q in range(3):
        x,y=O[...,q][viz],d[...,q][viz]; u=np.ones(len(x),bool)
        for _ in range(6): g=np.polyfit(x[u],y[u],1); e=np.abs(np.polyval(g,x)-y); u=e<=np.percentile(e,55)
        G.append(g)
    G=np.array(G).T
    if ganho: G=np.array(ganho,float)[:,None].repeat(3,1)
    print('troca',G.round(2).tolist(),'n',viz.sum()); m=nd.gaussian_filter(nd.binary_dilation(r&v,iterations=1).astype(float),.7)[...,None]; d=d.copy(); d[...,:3]=np.clip(d[...,:3]*(1-m)+(T_*G[0]+G[1])*m,0,255); return d
def atlas():
    n='gs6_bg0111_02_bm_nomip'; a=en(n); sh=a.shape; r=pol(a,[(1188,408),(1512,462),(1512,535),(1450,572),(1200,548),(1188,480)])
    def cor(v):
        c=(v[...,:3].max(-1)-v[...,:3].min(-1)>100)&~((v[...,2]>v[...,1])&(v[...,1]>v[...,0])); c=nd.binary_opening(c); o=c.copy()
        for k in range(1,12): o|=np.roll(c,(k//3,-k),(0,1))
        return o
    ls=('en','fr','de','zhcn','zhtw','ko','ja'); a,_=fundo(n,r,cor,5,a); q=r&(a[...,0]>a[...,1]*1.12)&(a[...,2]>a[...,1]*1.12)&(lum(a)>20); preenche(a,nd.binary_dilation(q,iterations=3)&r); guarda(a); FB=W/'BOOKOSB.TTF'
    VM,AM,VD,RS,RX,LM=(252,82,48),(250,232,60),(120,252,48),(250,62,150),(212,58,250),(180,232,52)
    M1,C1=cores(sh,'TEATRO',FB,[(1214,427),(1503,480),(1503,521),(1214,484)],[VM,AM,VD,RS,RX,LM],esp=.05); M2,C2=cores(sh,'PENROSE',FB,[(1217,504),(1437,527),(1437,560),(1217,543)],[AM]*7,esp=.04)
    for M,C in ((M1,C1),(M2,C2)):
        so=np.zeros(sh[:2])
        for k in range(1,9): so=np.maximum(so,np.roll(borda(M,3.6),(k//3,-k),(0,1)))
        cola(a,so,(4,5,12)); cola(a,borda(M,3.6),(246,246,250)); cola(a,borda(M,2.1),(10,10,14))
        m=M[...,None]; a[...,:3]=a[...,:3]*(1-m)+C*m
    sal(n,a)
def pic():
    n='dtc_move_bg0111_0'; d=ab(n); T_='gs6_bg0111_02_bm_nomip'; o,t=en(T_),ab(T_)
    o,t=rec(o,(1060,380,1540,590)),rec(t,(1060,380,1540,590)); D0=en(n); H=acha(o,D0,(1090,400,1520,580),(170,70,345,150),np.arange(.36,.46,.005),True); d=troca(d,o,t,H,(1,3))
    H2=acha(D0,D0,(285,60,345,160),(0,310,80,440),[1.],False)@H; e=troca(d,o,t,H2,(1,3)); d[256:]=e[256:]
    sal(n,d)
{"atlas":atlas,"pic":pic}[sys.argv[1]]() if __name__=='__main__' else 0
