# AA6: cartaz com carimbo CANCELADO (hd, normal e miniaturas item1_09_0/1)
from cartazes6 import *
from scipy.optimize import least_squares
def hd():
    n='event1_10_1_hd'; a=trupe(2,n); sh=a.shape; r=poli(sh,[(793,905),(1558,770),(1600,972),(828,1110)]); m=r&(a[...,1]<a[...,0]*.75); m=nd.binary_dilation(m,iterations=4); a[...]=preenche(a,m)
    M,_,_=flat('CANCELADO',W/'bahnschrift.ttf' if 0 else W/'framd.ttf',.012,esp=.02); q=[(822,957),(1552,828),(1578,948),(844,1078)]; cola(a,quad(sh,M,q),(186,42,6)); salva(nm(n),a)
    b=np.array(Image.fromarray(np.clip(a+.5,0,255).astype('uint8')).resize((2176,1280),Image.LANCZOS)).astype(float); o=en('event1_10_1'); d=np.abs(b-np.array(Image.fromarray(en(n).astype('uint8')).resize((2176,1280),Image.LANCZOS)).astype(float))[...,:3].max(-1); m=nd.gaussian_filter(nd.binary_dilation(d>10,iterations=3).astype(float),1)[...,None]; o[...,:3]=o[...,:3]*(1-m[...,:1])+b[...,:3]*m; salva(nm('event1_10_1'),o)
def mini():
    P0=None
    for i in(0,1):
        e0=en(f'event1_10_{i}'); e1=np.array(Image.open(SAI/f'{nm(f"event1_10_{i}")}.png').convert('RGBA')).astype(float); it=en(f'item1_09_{i}'); L=nd.gaussian_filter(lum(it),1.5); E=nd.gaussian_filter(lum(e0),6); Y,X=np.mgrid[112:380:3,34:468:3]; y=(Y-250)/150; x=(X-250)/230
        f=lambda p:(p[0]+p[1]*x+p[2]*y+p[3]*x*y+p[4]*x*x+p[5]*y*y,p[6]+p[7]*x+p[8]*y+p[9]*x*x+p[10]*y*y+p[11]*x*y)
        res=lambda p:np.clip(nd.map_coordinates(E,f(p)[::-1],order=1,mode='nearest')*p[12]+p[13]-L[Y,X],-60,60).ravel()
        s=P0 or least_squares(res,[1060,1060,0,0,0,0,620,0,620,-20,0,0,1,0],x_scale=[100,100,100,30,30,30,100,30,100,30,30,30,.1,5],diff_step=1e-3); P0=s; print(i,np.abs(s.fun).mean(),np.round(s.x,2))
        Y,X=np.mgrid[:512,:512].astype(float); n=4; new=np.zeros((512,512,3)); dd=np.zeros((512,512))
        D=np.abs(e1-e0)[...,:3].max(-1)>12
        for a_ in range(n):
            for b_ in range(n):
                y=(Y+(a_+.5)/n-.5-250)/150; x=(X+(b_+.5)/n-.5-250)/230; u,v=f(s.x); 
                for c in range(3): new[...,c]+=nd.map_coordinates(e1[...,c],[v,u],order=1,mode='nearest')/n/n
                dd+=nd.map_coordinates(D.astype(float),[v,u],order=1)/n/n
        m=np.clip(nd.gaussian_filter(nd.binary_dilation(dd>.05,iterations=2).astype(float),1),0,1)[...,None]*(it[...,3:]>250); g=np.clip(new*s.x[12]+s.x[13],0,255); it[...,:3]=it[...,:3]*(1-m)+g*m; salva(nm(f'item1_09_{i}'),it)
if __name__=='__main__': hd(); mini()
