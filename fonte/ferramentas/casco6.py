# AA6 DLC: casco do dirigivel em event5_02 (rodar depois de plantas6.py)
from docs6 import *
from cartazes6 import lat
n='event5_02_0'; o=carrega(n); a=np.array(Image.open(SAI/f'{nome(n)}.png').convert('RGBA')).astype(float); a[300:400,200:1080]=o[300:400,200:1080]
esq,dir_=caixa(a.shape,(422,320,748,383)),caixa(a.shape,(870,320,1038,383)); L=lum(o); f=nd.grey_closing(L,(1,61))-L; tin=(esq|dir_)&(f>14); cor=np.median(o[nd.binary_erosion(tin,iterations=3)][:,:3],0); bg=np.median(o[(esq|dir_)&~nd.binary_dilation(tin,iterations=4)][:,:3],0); print('tinta',cor,'fundo',bg)
for r in (esq,dir_):
    m=nd.binary_dilation(r&tin,iterations=2)&r; tx=o[...,:3]-nd.gaussian_filter(o[...,:3],(4,4,0)); g=nd.gaussian_filter1d(o[...,:3],1,axis=1)
    b=preenche(a.copy(),m); a[m,:3]=b[m][:,:3]; q=np.roll(tx,62,0); a[m,:3]+=np.clip(q[m],-8,8)*.8
al=linha(a.shape,'CAPELA VOADORA',W/'CENSCBK.TTF',(427,378),(1034,378),52,traco=.012)*(esq|dir_|caixa(a.shape,(1030,320,1040,383))); a[...,:3]*=1-al[...,None]*(1-cor/bg)
lat(a,(299,356),(366,356),22,np.median(o[362:368,310:360,:3],(0,1)),claro=tuple(np.percentile(o[335:355,303:364,:3],90,axis=(0,1)))); sg(n,a)
