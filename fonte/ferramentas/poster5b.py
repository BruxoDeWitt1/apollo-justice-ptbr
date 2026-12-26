# AA5: posteres nas provas e miniaturas
from cen import *
import sys
def mini(N,O_):
    """miniatura = cena inteira reduzida: cola a versao nova reduzida so onde mudou"""
    d=en(N); o,n=en(O_),ab(O_); w,h=d.shape[1],d.shape[0]; z=lambda v:cv2.resize(v[...,:3].astype(np.float32),(w,h),interpolation=cv2.INTER_AREA)
    print(N,d.shape,o.shape,'dif media sem corte %.1f'%np.abs(z(o)-d[...,:3]).mean()); return d,o,n
def cena(N,O_,cs=None,**k):
    d=en(N); o,n=en(O_),ab(O_); H=sift(o,d,cs); salva(nm(N),cobre(d,o,n,H,**k))
A_={'6':('event0_01_0_thumb','event0_01_0'),'1':('item1_31_0','event1_22_0'),'2':('event1_22_0_thumb','event1_22_0'),'3':('item2_01_0','event2_01_0'),'4':('item3_05_0','event3_04_0'),'5':('event3_04_0_thumb','event3_04_0')}
if __name__=='__main__': cena(*A_[sys.argv[1]],oc_=False,folga=1)
