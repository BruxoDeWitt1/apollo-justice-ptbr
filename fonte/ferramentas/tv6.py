# AA6: estudio da TV Tomada 2 (bg0112_01), camera (item1_17_0) e cena de escolha dtc_move_bg0112_0
from fundo7 import *; import sys
from teatro6 import troca,rec
from cartazes6 import logo,grad
CM=W/'comicbd.ttf'; FQ=W/'ARLRDBD.TTF'
def apaga(a,b,t,dil=2): r=pol(a,b); preenche(a,nd.binary_dilation(t(a)&r,iterations=dil)&r)
def reta(sh,p,q,e): return emquad(sh,'▌'[:0] or 'I',W/'arial.ttf',[(p[0],p[1]-e/2),(q[0],q[1]-e/2),(q[0],q[1]+e/2),(p[0],p[1]+e/2)]) if 0 else risco(sh,p,q,e)
def risco(sh,p,q,e):
    Y,X=np.mgrid[:sh[0],:sh[1]].astype(float); p,q=np.array(p,float),np.array(q,float); L=np.hypot(*(q-p)); d=(q-p)/L; s=np.clip((X-p[0])*d[0]+(Y-p[1])*d[1],0,L); return np.clip(e/2+.5-np.hypot(X-p[0]-s*d[0],Y-p[1]-s*d[1]),0,1)
def marca(a,O,X,cap,l0,l1,e,cor): cola(a,np.maximum(linha(a.shape,'Tomada 2',CM,O,X,cap,traco=.02),risco(a.shape,l0,l1,e)),cor)
def camera():
    n='item1_17_0'; a=en(n); r=[(384,288),(399,280),(440,264),(462,263),(462,270),(446,275),(405,289),(386,296)]; apaga(a,r,lambda v:lum(v)>66,2); guarda(a); marca(a,(398.5,286),(446,269.5),7.6,(387,291.5),(458,268),1.3,(238,238,238)); sal(n,a)
def atlas():
    n='gs6_bg0112_01_bm_nomip'; a=en(n); sh=a.shape
    for b,th,q,cor,m in (((18,1182,121,1231),82,[(25,1189),(117,1188),(109,1214),(25,1214)],(160,150,150),((36,1226),(83,1225.5),5.6,(27,1228.7),(95,1228),1.1,(190,200,200))),((250,1394,326,1429),176,[(253.5,1401),(322,1398),(321,1413),(254.5,1418)],(250,246,246),((260,1424.6),(309,1422.6),5.2,(254,1427),(315,1424.5),1.2,(250,250,250))),([(448,1176),(524,1184),(524,1219),(500,1215),(471,1213),(448,1210)],166,[(454,1181),(520,1188),(518,1203),(455,1199.5)],(255,255,255),((458,1208.2),(505,1213.4),5.2,(452,1208.7),(515,1216),1.1,(235,240,238)))):
        apaga(a,b,lambda v:v[...,0]>th-60 if th>150 else v[...,0]>70,2); guarda(a); cola(a,emquad(sh,'EQUIPE',FQ,q,esp=.05,traco=.028),cor); marca(a,*m)
    for b,m in (([(1700,1308),(1812,1306),(1813,1324),(1702,1326)],((1722,1318.6),(1801,1317),8,(1702,1323),(1812,1320.5),1.4,(255,255,255))),([(1836,1304),(1938,1301),(1940,1317),(1837,1322)],((1846,1314.8),(1920,1312.8),7.8,(1836,1318.7),(1938,1315),1.4,(255,255,255)))):
        apaga(a,b,lambda v:v[...,0]>172,2); guarda(a); marca(a,*m)
    painel(a); sal(n,a)
def painel(a):
    n='gs6_bg0112_01_bm_nomip'; sh=a.shape; KA=F/'fot-kafutechnostd-e.otf'; o=a.copy()
    # letreiro: apaga as duas linhas em ingles com o fundo das versoes francesa/chinesa e o resto por continuidade
    r=pol(a,[(1232,556),(1402,534),(1409,566),(1480,560),(1484,563),(1512,557),(1554,572),(1556,612),(1470,628),(1230,650),(1218,640),(1218,598),(1233,590)])
    ls,A=pilha(base(nm(n))); fr=A[ls.index('fr')].astype(float); q=r&~pol(a,[(1222,585),(1258,545),(1300,530),(1390,520),(1510,535),(1524,600),(1420,632),(1225,650)]); a[q]=fr[q]; preenche(a,r&~q); guarda(a)
    def dist(M,r1,c): cola(a,borda(M,r1),c)
    def titulo(M,ouro):
        so=np.zeros(sh[:2]); 
        for k in range(0,6): so=np.maximum(so,np.roll(borda(M,6.6),(k,k//2),(0,1)))
        cola(a,so,(128,98,48)); dist(M,6.6 if ouro else 5.4,(214,172,88) if ouro else (8,6,8)); dist(M,5. if ouro else 5.,(10,8,8))
        y,x=np.nonzero(M>.02); Y,X=np.mgrid[:sh[0],:sh[1]]; f=.5+.5*np.sin((X*1.1+Y*.6)/9.)*np.sin((X*.35-Y)/13.); c0,c1=((228,180,92),(255,226,150)) if ouro else ((196,34,58),(238,112,134)); C=np.array(c0,float)*(1-f[...,None]**2)+np.array(c1,float)*f[...,None]**2; m=M[...,None]; a[...,:3]=a[...,:3]*(1-m)+C*m
    titulo(emquad(sh,'Escândalo',KA,[(1229,597),(1546,563),(1546,610),(1229,639)],esp=.04,traco=.01),False)
    titulo(emquad(sh,'Aposta no',KA,[(1240,560),(1398,541),(1398,569),(1240,588)],esp=.03),True)
    # tela
    am=lambda v:((v[...,0]>205)&(v[...,2]<150)&(v[...,0]>v[...,2]+70)); t=pol(a,[(1240,652),(1502,636),(1508,672),(1244,690)]); z=nd.binary_dilation(am(a)&t,iterations=3)&t; b_,_=fundo(n,t,am,3,a.copy()); a[z]=b_[z]
    cx=pol(a,[(1243,703),(1334,686),(1347,756),(1254,776)]); z=nd.binary_dilation(cx&~((np.abs(a[...,0]-88)<26)&(np.abs(a[...,1]-86)<26)&(a[...,2]>215)),iterations=1)&cx; preenche(a,z)
    ro=lambda v:(v[...,0]>v[...,1]*1.18)&(v[...,0]>195)&(v[...,2]>v[...,1]*1.02); t=pol(a,[(1346,692),(1500,684),(1500,702),(1346,710)]); b_,_=fundo(n,t,ro,3,a.copy()); z=nd.binary_dilation(ro(a)&t,iterations=2)&t; a[z]=b_[z]; preenche(a,z&caixa(sh,(1340,690,1362,712))); guarda(a)
    FB=W/'arialbd.ttf'
    M=emquad(sh,'ASSASSINATO MÁGICO',FB,[(1247,661),(1503,646),(1503,668),(1247,684.5)],traco=.02,esp=.01); cola(a,borda(M,3.),(255,42,38)); cola(a,M,(255,250,52))
    for i,x in enumerate(('Imagens','exclusivas','sem cortes!')):
        dx,dy=i*3.8,i*21.5; w=(66,78,82)[i]; M=linha(sh,x,FB,(1249+dx,721+dy),(1249+dx+w,721+dy-w*.215),13.5,traco=.02); cola(a,borda(M,2.),(26,26,34)); cola(a,M,(246,238,112))
    M=linha(sh,'Perfurado ao vivo!',FB,(1356,706),(1496,697.5),10.5,traco=.01); cola(a,borda(M,1.8)*.85,(255,255,255)); cola(a,M,(255,92,150))
def pic():
    n='dtc_move_bg0112_0'; d=en(n); T_='gs6_bg0112_01_bm_nomip'; o,t=en(T_),ab(T_)
    for cs,cd,E in (((12,1160,128,1230),(30,212,115,256),np.arange(.35,.62,.01)),((238,1385,335,1465),(290,165,355,222),np.arange(.35,.56,.01)),((238,1385,335,1465),(8,424,75,482),np.arange(.35,.56,.01)),((1690,1290,1945,1400),(322,442,474,512),np.arange(.42,.56,.01))):
        H=acha(o,d,cs,cd,E,'aspecto'); d=troca(d,rec(o,cs),rec(t,cs),H,(1,0) if cs[0]==12 else None)
    H=sift(rec(o,(1200,440,1590,650)),rec(d,(232,262,425,325)),None,2.); x=(1215,450,1580,650); k=pol(o,[(1200,648),(1590,622),(1590,700),(1200,700)]); t=t.copy(); t[k]=o[k]; d=troca(d,rec(o,x),rec(t,x),H); sal(n,d)
{'atlas':atlas,'cam':camera,'pic':pic}[sys.argv[1]]() if __name__=='__main__' else 0
