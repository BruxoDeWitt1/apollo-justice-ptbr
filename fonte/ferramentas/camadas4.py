# AA4: 5 camadas de quadradinhos do raio-X, refeitas a partir da imagem final traduzida. Uso: camadas4.py 05
import sys
from cen import *
k='x'+sys.argv[1]; o=lum(en(k+'_05')); t=lum(ab(k+'_05')); cl_=lum(cl(k+'_05')); L=[en(f'{k}_0{i}') for i in range(5)]; h,w=L[0].shape[:2]
U=np.max([a[...,3]>128 for a in L],0); esc=lambda v:1-v/255
# acha escala/posicao da camada dentro da imagem grande
C_=np.zeros((h,w),np.float32)
for a in L: C_=np.maximum(C_,(a[...,3]/255*(1-lum(a)/140).clip(0,1)).astype(np.float32))
from scipy.optimize import minimize
D=esc(o).astype(np.float32); g=lambda v,q:cv2.GaussianBlur(v,(0,0),q); C_[:,:]=C_
def custo(p,A,B):
    sx,sy,x,y=p[0],p[1],p[2]*100,p[3]*100; V=cv2.warpAffine(B,np.float32([[sx,0,x],[0,sy,y]]),(w,h),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP); a_=A[40:700,20:-20].ravel(); b_=V[40:700,20:-20].ravel(); return -np.corrcoef(a_,b_)[0,1]
hp=lambda v,q:g(v,q)-g(v,q*5)
best=None
for sy in (.72,.75,.78,.81):
    for y in (2.1,2.25,2.4,2.55):
        r=minimize(custo,[.806,sy,6.66,y],args=(hp(C_,6),hp(D,5)),method='Nelder-Mead',options={'initial_simplex':[[.806,sy,6.66,y],[.815,sy,6.66,y],[.806,sy+.02,6.66,y],[.806,sy,6.76,y],[.806,sy,6.66,y+.12]],'maxiter':90}); best=r if best is None or r.fun<best.fun else best
p=best.x
for q in (4,2.5): p=(r:=minimize(custo,p,args=(hp(C_,q),hp(D,q*.8)),method='Nelder-Mead',options={'initial_simplex':[p]+[p+np.eye(4)[i]*[.006,.006,.03,.03][i] for i in range(4)],'maxiter':200})).x
M=np.float32([[p[0],0,p[2]*100],[0,p[1],p[3]*100]]); print(k,'casou',round(-r.fun,3),p.round(4))
def pega(im): return cv2.warpAffine(im.astype(np.float32),M,(w,h),flags=cv2.INTER_AREA|cv2.WARP_INVERSE_MAP)
Lo,Lt=pega(o),pega(t); gy,gx=(np.arange(h)-6)//7+1,(np.arange(w)-6)//7+1
G=gy[:,None]*200+gx[None]; idx=np.arange(G.max()+1); mean=lambda v:nd.mean(v,G,idx); mo,mt=np.nan_to_num(mean(Lo),nan=255),np.nan_to_num(mean(Lt),nan=255); mn=nd.minimum(Lo,G,idx)
lay=np.stack([np.nan_to_num(mean(a[...,3]>128))>.5 for a in L]); on=lay.any(0)
for q in range(0,256,16):
    z=(mo>=q)&(mo<q+16); 
    if z.sum()>20: print(q,int(z.sum()),round(float(on[z].mean()),2),end=' | ')
print()
c=np.linspace(0,255,33); pr=np.array([on[(mo>=a)&(mo<a+16)].mean() if ((mo>=a)&(mo<a+16)).sum()>15 else np.nan for a in c]); ok=~np.isnan(pr); pr=np.interp(np.arange(256),c[ok]+8,pr[ok])
mud=np.abs(mt-mo)>4; rng=np.random.default_rng(int(sys.argv[1],16)); u=rng.random(len(idx)); dl=np.nan_to_num(mean(pega(cl_-t)),nan=0); T_=178 if k in('x05','x09') else 205; novo=np.where(mud,(dl>26)|(mt<T_)&(u<.9)&(mt>=0)&(dl>8)|(mt<T_-12)&(u<.6),on); novo[~np.isin(idx,G)]=False
peso=lay.sum(1)/lay.sum(); esc_=rng.choice(5,len(idx),p=peso); dono=np.where(mud|~on,esc_,lay.argmax(0))
print('mudou',int(mud.sum()),'ligados',int(on.sum()),'->',int(novo.sum()))
# cor em funcao da luz
rgb=np.zeros((h,w,3)); 
for a in L: z=a[...,3]>128; rgb[z]=a[z][:,:3]
z=nd.binary_erosion(U,iterations=1); tab=[]; 
for q in range(0,256,8):
    j=z&(Lo>=q)&(Lo<q+8); tab.append(np.median(rgb[j],0) if j.sum()>40 else [np.nan]*3)
tab=np.array(tab); ok=~np.isnan(tab[:,0]); xs=np.arange(4,256,8)[ok]; 0 and print(np.c_[xs,tab[ok]].astype(int).tolist())
nova=np.stack([np.interp(Lt,xs,np.sort(tab[ok][:,c_])) for c_ in range(3)],-1); base=np.where((U&~nd.binary_dilation(np.isin(G,idx[mud]),iterations=1))[...,None],rgb,nova)
R=[]
for i,a in enumerate(L):
    b=a.copy(); al=np.where((novo&(dono==i))[G],255.,0.); troca_=np.isin(G,idx[mud]); b[...,3]=np.where(troca_,al,a[...,3]); m=troca_&(al>0); b[m,:3]=nova[m]; m0=troca_&(al==0); b[m0,:3]=a[...,:3][a[...,3]<3].mean(0) if False else nova[m0]
    sal(f'{k}_0{i}',b); R.append(b)
if len(sys.argv)>2:
    g=lambda A:np.max([a[...,3:]/255*255*(1-lum(a)[...,None]/160).clip(0,1) for a in A],0)[...,0]
    cv2.imwrite(sys.argv[2],np.hstack([g(L),g(R),g(R[:2])]))
