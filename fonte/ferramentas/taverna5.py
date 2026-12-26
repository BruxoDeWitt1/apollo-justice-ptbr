# AA5: Taverna do Perigo (fundo e cena de escolha) e cartaz de procurado
from cen import *
T0='gs5_bg0203_00_bm_nomip'; PIC='dtc_move_pic11'
lar=lambda v:(v[...,0]>v[...,2]*1.9)&(v[...,0]>v[...,1]*1.45)&(v[...,0]>75)
def fundo_():
    o=en(T0); a=o.copy(); sh=a.shape; r=pol(a,[(700,795),(1330,795),(1330,870),(1180,915),(840,915),(700,865)]); a=limpo(T0,r,lar,4,a=a)
    M=faixa(sh,'TAVERNA DO PERIGO',W/'ROCCB___.TTF',(735,1287),[(735,801),(1010,850),(1287,801)],[(735,842),(1010,897),(1287,842)],esp=.05)
    a=pinta_(a,o,M,r&nd.binary_erosion(lar(o),iterations=2),tex=.6)
    r=pol(a,[(1741,980),(1833,980),(1833,1002),(1741,1002)]); q=o.copy(); m=nd.binary_dilation(r&(lum(q)<62),iterations=3); a=preenche(a,m)
    M=poe(sh,'PROCURADO',W/'ROCKEB.TTF',1744,1829,999.5,15.5,alin='c'); return pinta_(a,o,M*.95,r,cor=(36,29,16))
lar2=lambda v:(v[...,0]>v[...,2]*1.7)&(v[...,0]>v[...,1]*1.35)&(v[...,0]>82)
def cena():
    o,c,n=en(T0),cl(T0),ab(T0); d=en(PIC); I=[]; A=[(810.9,824.5),(1222.6,880),(966,899),(1019.6,899)]; Bc=np.array([(293.8,87.9),(495.7,115.4),(372.5,123.9),(398.7,123.9)])
    esc=lambda v:lum(v)<58
    H=pontos(A,Bc,o,d,(830,815,1215,900)); H2=np.array([[1,0,-277.4],[0,1,255.7],[0,0,1]])@H
    if 1: H2=pontos(A,Bc+[-277.4,255.7],o,d,(830,815,1100,900))
    bx=(600,730,1420,960); I=[(o,c,n,H,lar2,2,bx),(o,c,n,H2,lar2,2,bx),(o,c,n,H2,esc,1,(1735,975,1842,1008))]
    return leva(PIC,I)
if __name__=='__main__':
    import sys
    if len(sys.argv)<2: sal(T0,fundo_())
    salva(nm(PIC),cena())
