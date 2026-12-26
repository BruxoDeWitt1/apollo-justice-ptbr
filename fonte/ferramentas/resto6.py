# AA6: variacoes de cenas ja traduzidas (miniaturas da galeria e rabisco na parede)
from docs6 import *
import glob
def ab(f): return np.array(Image.open(f).convert('RGBA')).astype(float)
R_='../ref_nomes/png/'
for ev in ('event1_10_0','event1_23_1','event2_24_0'):
    t=glob.glob(R_+f'*gs6_eventcut__{ev}_thumb*')[0]; g=glob.glob(R_+f'*gs6__2_doc__22_evtcut__tex__{ev}_iml*')[0]; T=Image.open(t).convert('RGB'); G=Image.open(g).convert('RGB'); ta=np.array(T).astype(float); best=(1e9,)
    for w in range(1900,G.width+1,16):
        for h in range(1060,G.height+1,20):
            for x in sorted({0,(G.width-w)//2}):
                for y in sorted({0,(G.height-h)//2}):
                    q=np.array(G.crop((x,y,x+w,y+h)).resize((T.width//4,T.height//4),Image.BOX)).astype(float); e=np.abs(q-np.array(T.resize((T.width//4,T.height//4),Image.BOX))).mean()
                    if e<best[0]: best=(e,(x,y,x+w,y+h))
    o=np.array(G.crop(best[1]).resize(T.size,Image.LANCZOS)).astype(float); nv=np.array(Image.open('../traducao/imagens/nomes/'+Path(g).name).convert('RGB').crop(best[1]).resize(T.size,Image.LANCZOS)).astype(float); a=ab(t); d=np.abs(nv-o).max(-1)>6; m=nd.gaussian_filter(nd.binary_dilation(d,iterations=2).astype(float),1)[...,None]; a[...,:3]=a[...,:3]*(1-m)+nv*m; salva(Path(t).stem,a); print(ev,'erro',round(best[0],2),best[1],T.size)
o=carrega('event1_33_0'); n=ab(SAI/f"{nome('event1_33_0')}.png"); d=np.abs(n-o)[...,:3].max(-1)>0; ys,xs=np.nonzero(d); J=(slice(ys.min()-3,ys.max()+4),slice(xs.min()-3,xs.max()+4)); print('area',xs.min(),ys.min(),xs.max(),ys.max())
for v in ('event1_33_1','event1_33_2'):
    b=carrega(v); A,B=o[J][...,:3],b[J][...,:3]; k=(A.ravel()@B.ravel())/(A.ravel()@A.ravel()); print(v,'ganho',k.round(3),'dif',np.abs(A*k-B).mean().round(2)); mm=d[J][...,None]; b[J][...,:3]=np.where(mm,np.clip(B+(n[J][...,:3]-A)*k,0,255),B); sg(v,b)
