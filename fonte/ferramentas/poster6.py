# AA6: posteres do teatro nos cenarios (artes planas ja traduzidas event1_23_0 / event1_10_0, encaixadas em perspectiva)
from fundo7 import *; import sys
from cartazes6 import logo
PO,TR='event1_23_0','event1_10_0'
def rec(o,b): k=caixa(o.shape,b); return np.where(k[...,None],o,0)
def trucy(d,cd,oc=False,viz=2.5,rod=True):
    o,t=en(PO),ab(PO); H=sift(o,rec(d,cd),(550,85,1550,1275),viz); r=np.zeros(o.shape[:2],bool); r[84:460,556:1552]=1; r[1020:1275 if rod else 1150,556:1552]=1
    return cobre(d,o,t,H,reg=r&(np.abs(o-t).max(-1)>4),oc_=oc),H
def carta():
    n='gs6_bg0111_01_bm_nomip'; d,H=trucy(en(n),(95,1095,450,1880)); sh=d.shape
    r=pol(d,[(100,1818),(200,1783),(330,1738),(400,1718),(403,1751),(330,1778),(292,1810),(104,1868)]); d,_=fundo(n,r,lambda v:(v[...,:3].min(-1)>200)|((v[...,:3].min(-1)>168)&(lum(v)>200)),2,d); guarda(d)
    FB=F/'fot-rodincattleyapro-b.otf'
    for t,O,X in (('Com: Trucy Wright (Trupe Gramarye), Bonny de Fama e Mr. Ério',(104,1839),(398,1739)),('Produtor executivo: Roger Ibopetti (TV Tomada 2)',(104,1862),(335,1783))): logo(d,linha(sh,t,FB,O,X,6.6,traco=.02),(255,255,255),[(.8,1.5,(70,110,130),.55)])
    sal(n,d)
def camarim():
    n='gs6_bg0113_00_bm_nomip'; d,H=trucy(en(n),(235,565,480,1010)); o,t=en(TR),ab(TR); H=sift(o,rec(d,(490,870,810,1150)),None); d=cobre(d,o,t,H,oc_=False); sal(n,d)
def pic(k):
    n=f'dtc_move_bg{k}_0'; d=en(n)
    if k=='0111': d,_=trucy(d,(25,110,140,256),oc=False)
    if k=='0113':
        d,_=trucy(d,(10,0,130,100),oc=False); o,t=en(TR),ab(TR); H=sift(o,rec(d,(135,35,290,165)),None,2); D0=d.copy(); d=cobre(d,o,t,H); k=pol(d,[(228,143),(240,137),(262,133),(300,130),(345,128),(345,200),(228,200)]); d[k]=D0[k]
    sal(n,d)
{'carta':carta,'camarim':camarim,'p1':lambda:pic('0111'),'p3':lambda:pic('0113')}[sys.argv[1]]() if __name__=='__main__' else 0
