# AA5: chamadas pequenas do jornal da cena event3_03_0 (rodar depois de cenas5.py) e jornal do patio (gs5_bg0300_09_bm); placa PERIGO da taverna
from cen import *
import sys
E3='event3_03_0'; J9='gs5_bg0300_09_bm'
def tinta(a,M,r):
    k=nd.gaussian_filter(M,.7)[...,None]; a[...,:3]*=1-k*(1-np.array(r)); return a
def cena():
    a=ab(E3); sh=a.shape; FC=W/'courbd.ttf'; ver=lambda v:(v[...,0]-v[...,1]>14)
    r=pol(a,[(998,930),(1180,852),(1232,868),(1345,890),(1358,930),(1320,1012),(1190,1062),(1060,1062)]); q=nd.binary_dilation(r&ver(a),iterations=4)&r; preenche(a,q); g=[]
    M=np.zeros(sh[:2]); d=np.array((.94,-.34)); u=(-.34,-.94)
    for i,(t,L) in enumerate((('Ato Final do',215),('Tórrido Triângulo',305),('Amoroso da Diaba',288),('do Campus,',180),('Juniper Woods',235))):
        O=np.array((1019,968.))+i*np.array((18.5,32.)); M=np.maximum(M,linha(sh,t,FC,tuple(O),tuple(O+d*L),21,perp=u,traco=.012))
    pap=nd.binary_erosion(nd.binary_closing((lum(a)>105)&(np.abs(a[...,0]-a[...,2])<22),iterations=2),iterations=1); lb,k=nd.label(pap); pap=lb==lb[930,1200]; tinta(a,M*nd.gaussian_filter(pap.astype(float),.7),(.78,.40,.52))
    r=pol(a,[(1300,566),(1455,480),(1466,448),(1493,447),(1512,437),(1535,427),(1558,418),(1562,432),(1571,455),(1584,482),(1590,498),(1450,556),(1330,602)]); q=nd.binary_dilation(r&ver(a),iterations=4)&r; preenche(a,q); M=np.zeros(sh[:2]); d=np.array((.93,-.368)); u=(-.368,-.93)
    for t,O,L in (('Nosso herói do',(1481,480),230),('curso de promotoria',(1331,581),322)): O=np.array(O,float); M=np.maximum(M,linha(sh,t,FC,tuple(O),tuple(O+d*L),19,perp=u,traco=.012))
    lim=pol(a,[(1300,400),(1552,400),(1560,432),(1570,456),(1583,482),(1592,503),(1450,620),(1300,620)]).astype(float); return tinta(a,M*nd.gaussian_filter(lim,.7),(.82,.60,.52))
def patio():
    o,n=en(E3),ab(E3); d=en(J9); H=sift(o,d,(300,100,1500,1100)); d=cobre(d,o,n,H,(330,130,1345,720),oc_=False); m=nd.gaussian_filter(pol(d,[(648,800),(702,782),(702,806),(676,816),(650,824)]).astype(float),1)[...,None]; d=d*(1-m)+en(J9)*m; k=limpo(J9,pol(d,[(640,836),(640,820),(665,808),(700,795),(715,800),(715,822),(690,836)]),lambda v:lum(v)<150,2); m=nd.gaussian_filter(pol(d,[(650,829),(652,822),(670,814),(690,806),(693,811),(689,814),(681,820),(672,824),(664,825)]).astype(float),.7)[...,None]; d=d*(1-m)+k*m; return cobre(d,o,n,H,(990,850,1360,1070),oc_=False)
def perigo():
    n='gs5_bg0203_01_bm_nomip'; a=en(n); r=pol(a,[(688.5,1531),(734,1531),(734,1543),(688.5,1543)]); q=r&((a[...,0]>a[...,2]-12)); a[r,:3]=np.median(a[pol(a,[(690,1545.8),(731,1545.8),(731,1547),(690,1547)]),:3],0)*0+np.array((172,196,204.)); guarda(a,(slice(1525,1548),slice(684,738)))
    cola(a,nd.gaussian_filter(emquad(a.shape,'PERIGO',W/'arialbd.ttf',[(690,1533),(733,1533),(733,1541.5),(690,1541.5)],esp=.03),.35),(196,28,40)); sal(n,a); c='dtc_move_pic11'; d=ab(c); H=acha(en(n),en(c),(655,1524,738,1558),(255,475,320,512),np.arange(.42,.56,.005),'aspecto'); salva(nm(c),cobre(d,en(n),a,H,(686,1529,735,1545),oc_=False,folga=1))
if __name__=='__main__':
    k=sys.argv[1]
    if k=='1': salva(nm(E3),cena()); salva(nm(J9),patio())
    if k=='2': perigo()
