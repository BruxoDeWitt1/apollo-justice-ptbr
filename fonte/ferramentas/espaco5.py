# AA5: Centro Espacial (placas, visor da passarela, fitas de isolamento, escada de emergencia)
from cen import *
import sys
from PIL import ImageDraw,ImageFont
P4='gs5_bg0400_04_bm_nomip'; P6='gs5_bg0400_06_bm_nomip'; P2='gs5_bg0402_02_bm_nomip'; P3='gs5_bg0403_01_bm'; PE='gs5_bg0404_02_bm_nomip'
SR=F/'fot-seuratpron-m.otf'
def g_(a,b): guarda(a,(slice(b[1],b[3]),slice(b[0],b[2])))
def alfa(a,b,L):
    """peca so com letras em fundo transparente: apaga a caixa b e poe [(mascara,cor)]"""
    s=(slice(b[1],b[3]),slice(b[0],b[2])); a[s][...,3]=0; g_(a,b)
    for M,c in L:
        q=M[s]; m=q>0; a[s][...,:3][m]=c; a[s][...,3]=np.maximum(a[s][...,3],q*255)
    return a
def trancada():
    a=en(P4); sh=a.shape; b=pol(a,[(372,104),(650,104),(650,151),(372,151)]); q=nd.binary_dilation(b&(a[...,0]>45),iterations=2)&b; o=a.copy(); preenche(a,q); g_(a,(350,85,680,170)); M=poe(sh,'TRANCADA',W/'GOTHIC.TTF',384,640,145,36,traco=.022,alin='c',esp=.08); cola(a,M,(232,106,58)); return a
def aviso():
    a=en(P6); sh=a.shape; f=(238,96,96); alfa(a,(375,60,712,142),[(poe(sh,'Atenção!',W/'unispace bd.ttf',384,704,128,56,traco=.0),(253,100,100))])
    M=np.zeros(sh[:2])
    for i,t in enumerate(('Uso obrigatório','de capacete.','Use o aparelho','lunar com','responsabilidade.')): M=np.maximum(M,poe(sh,t,SR,384,722,190+i*48,22,traco=.022,esp=.03,maxw=330))
    cinza=en(P6)[150:390,380:712]; cor=np.median(cinza[cinza[...,3]>250][:,:3],0); alfa(a,(375,150,722,392),[(M,cor)])
    alfa(a,(355,640,765,718),[(poe(sh,'PERIGO!',F/'mstiffheihk-bold.otf',364,752,711,60,traco=.02,alin='c',esp=.02),(253,0,0))]); return a
def letreiro():
    a=en(P2); sh=a.shape; o=a.copy(); vd=lambda v:(v[...,1]>v[...,0]+8)&(v[...,1]>v[...,2]+4); r=pol(a,[(1026,255),(1060,232),(1130,222),(1200,200),(1300,192),(1450,188),(1592,190),(1592,285),(1400,292),(1230,306),(1034,322)])
    a=limpo(P2,r,vd,5,a=a); g_(a,(1015,180,1605,330)); nuc=vd(o)&(lum(o)>105)&r; tp=[(1040,252),(1130,232),(1230,219),(1400,208),(1575,203)]; bs=[(1040,299),(1130,290),(1230,283),(1400,273),(1575,267)]
    M=np.zeros(sh[:2])
    for t,X in (('CENTRO',(1040,1188)),('ESPACIAL',(1207,1390)),('COSMOS',(1410,1577))): M=np.maximum(M,faixa(sh,t,W/'ARIALNB.TTF',X,tp,bs,esp=.055,traco=.032,cis=9))
    E=np.zeros(sh[:2])
    for i in range(1,8): E=np.maximum(E,nd.shift(M,(i*.9,i*.8),order=1))
    cola(a,nd.gaussian_filter(np.maximum(E,borda(M,1.4)),.4),(34,84,38)); 
    x=np.arange(sh[1]); cor=np.stack([np.interp(x,(1040,1150,1260,1420),c) for c in ((196,168,132,116),(234,214,200,190),(182,150,112,92))],-1)[None]; y=np.arange(sh[0])[:,None]; luz=np.clip((y-np.interp(x,(1040,1230,1575),(252,219,203))[None])/62,0,1)[...,None]; cor=cor*(1.1-.2*luz); m=M[...,None]; a[...,:3]=a[...,:3]*(1-m)+np.clip(cor,0,255)*m; return a
def fitas():
    a=en(P3); sh=a.shape; ls,A=pilha(base(nm(P3))); HF=W/'FRAHV.TTF'
    for b,(O,X,h),t in (((456,1214,830,1248),((466,1241.7),(826,1232.7),12.5),'POLÍCIA    NÃO ULTRAPASSE    POLÍCIA    NÃO UL'),((456,1264,830,1288),((462,1283),(826,1283),12),'NÃO ULTRAPASSE    POLÍCIA    NÃO ULTRAPASSE'),((354,1352,940,1386),((358,1379),(944,1379),18),'POLÍCIA    NÃO ULTRAPASSE    POLÍCIA    NÃO UL'),((359,1409,936,1441),((363,1435),(928,1435),18),'NÃO ULTRAPASSE    POLÍCIA    NÃO ULTRAPASSE')):
        J=(slice(b[1],b[3]),slice(b[0],b[2])); V=A[:,J[0],J[1]].astype(float); L=np.stack([lum(v) for v in V]); k=L.argmax(0); y,x=np.indices(k.shape); q=V[k,y,x]; op=q[...,3]>200; l=np.where(op,lum(q),0); mx=nd.gaussian_filter(nd.maximum_filter(l,(5,21)),(1,5)); esc_=(l<mx*.86)&op&nd.binary_erosion(op,iterations=1); q2=a[J].copy(); e=nd.binary_dilation(np.abs(V-V[:1]).max((0,-1))>12,iterations=1)&op; q2[e]=q[e]; a[J]=q2; z=np.zeros(sh[:2],bool); z[J]=nd.binary_dilation(esc_,iterations=1)&op&nd.binary_erosion(op); preenche(a,z)
        if b[0]==354: a[1356:1383,921:933]=a[1356:1383,920:921]
        if b[0]==359: a[1412:1438,927:935]=a[1412:1438,926:927]
        g_(a,b); M=linha(sh,t,HF,O,X,h,perp=(0,-1)); M*=nd.gaussian_filter((nd.binary_erosion(a[...,3]>200)).astype(float),.5); z=np.zeros(sh[:2]); z[J]=M[J]; a[...,:3]*=1-nd.gaussian_filter(z,.35)[...,None]*(1-np.array((.31,.30,.5)))
    # visor
    G='A .##. #..# #..# #..# #### #..# #..# #..# #..#|C .##. #..# #... #... #... #... #... #..# .##.|D ###. #..# #..# #..# #..# #..# #..# #..# ###.|E #### #... #... #... ###. #... #... #... ####|G .##. #..# #... #... #.## #..# #..# #..# .##.|I ### .#. .#. .#. .#. .#. .#. .#. ###|M #...# ##.## #.#.# #.#.# #...# #...# #...# #...# #...#|N #...# ##..# ##..# #.#.# #.#.# #..## #..## #...# #...#|O .##. #..# #..# #..# #..# #..# #..# #..# .##.|P ###. #..# #..# #..# ###. #... #... #... #...|R ###. #..# #..# #..# ###. #.#. #.#. #..# #..#|S .##. #..# #... #... .##. ...# ...# #..# .##.|T ##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#.. ..#.. ..#..|U #..# #..# #..# #..# #..# #..# #..# #..# .##.|, .. .. .. .. .. .. .. .# .#'
    G={g[0]:np.array([[c=='#' for c in l] for l in g[2:].split(' ')]) for g in G.split('|')}
    def led(t,x0,topo,ph,pw,cx=None):
        k=6; w=sum((3 if c==' ' else G[{'É':'E','Ç':'C'}.get(c,c)].shape[1]+1) for c in t)-1; q=np.zeros((13,w),bool); x=0
        for c in t:
            if c==' ': x+=3; continue
            g=G[{'É':'E','Ç':'C'}.get(c,c)]; q[2:11,x:x+g.shape[1]]|=g
            if c=='É': q[0,x+2:x+4]=1
            if c=='Ç': q[11,x+1]=1
            x+=g.shape[1]+1
        W_=round(w*pw); H_=round(13*ph); im=np.array(Image.fromarray((np.kron(q,np.ones((k,k)))*255).astype('uint8')).resize((W_,H_),Image.BOX))/255; M=np.zeros(sh[:2]); X=x0 if cx is None else round(cx-W_/2); y=round(topo-2*ph); M[y:y+H_,X:X+W_]=im; return M
    v=(253,0,0); alfa(a,(1296,1620,1512,1666),[(led('ATÉ NO ESPAÇO',1303,1632,3,2.5),v)]); alfa(a,(1296,1692,1512,1744),[(led('SEGURANÇA PRIMEIRO',1302,1704,3,2.3),v)])
    r=pol(a,[(1303,1783),(1513,1783),(1513,1814),(1303,1814)]); a[r,:3]=v; g_(a,(1296,1776,1512,1820)); cola(a,led('SEGURANÇA PRIMEIRO',1303,1785,2.6,2.3,cx=1410.5),(12,0,8)); return a
def escada():
    a=en(PE); sh=a.shape; e,d=a[959:988,1759:1764].mean(1),a[959:988,1847:1852].mean(1); t=np.linspace(0,1,89)[None,:,None]; a[959:988,1761:1850]=e[:,None]*(1-t)+d[:,None]*t; g_(a,(1745,950,1866,1000)); FB=W/'bahnschrift.ttf'; M=np.maximum(poe(sh,'ESCADA DE',W/'FRADMCN.TTF',1762,1850,970.8,10.5,alin='c',esp=.08),poe(sh,'EMERGÊNCIA',W/'FRADMCN.TTF',1758,1854,986.5,10.5,alin='c',esp=.06)); cola(a,M*.92,(44,32,34)); return a
A_={'1':(P4,trancada),'2':(P6,aviso),'3':(P2,letreiro),'4':(P3,fitas),'5':(PE,escada)}
if __name__=='__main__':
    for k in sys.argv[1]:
        if k in A_: n,f=A_[k]; sal(n,f())
