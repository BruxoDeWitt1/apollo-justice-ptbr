# Miniatura da prova "chinelos" (AA4, it0017): "Clínica Médici" ao longo da linha central da tira de cada chinelo,
# medida no texto original ("The Meraktis C"), inteiro dentro da face escura da tira (sem passar da dobra nem do contorno).
# uso: python chinelo4.py  -> salva traducao/imagens/nomes/...it0017... e ref_nomes/chinelo_cmp.png (original | novo, 4x)
import sys
sys.path.insert(0,__import__('os').path.dirname(__file__))
from clinica import *
from scipy.interpolate import splprep,splev
n=G+'08_thumbnail__evidence__it0017_iml3.en'; a=abre(n); sh=a.shape
R=poli(sh,[(108,308),(104,250),(120,212),(145,186),(170,172),(200,176),(202,200),(170,230),(148,262),(146,305)])|poli(sh,[(194,194),(191,150),(222,104),(240,93),(272,97),(272,104),(244,130),(226,160),(226,194)])
tinta=lambda z:(z[...,1]-z[...,0]<112)&(z[...,0]>45)  # letra branca e serrilhado; tira e dobra verdes ficam acima de 120
ja=abre(n[:-3]); o=limpa(a,R,tinta,ja,2)
# topo do chinelo de tras: o "C" ingles cobria o contorno preto; ali a versao japonesa esta limpa -> copia dela
Z=caixa(sh,(238,88,284,102)); K=nd.binary_dilation(tinta(ja)&(lum(ja)>150),iterations=1)
o[Z&~K]=ja[Z&~K]; o=preenche(o,Z&K)
def base(centro,alt,f=.42):
    """linha central do texto -> linha de base (desloca para o lado de baixo das letras)"""
    c=np.array(centro,float); tg=np.gradient(c,axis=0); tg/=np.hypot(*tg.T)[:,None]; nrm=np.c_[-tg[:,1],tg[:,0]]
    return [tuple(p) for p in c+nrm*alt*f]
# linha central (x,y) lida na grade do original; termina antes da dobra (esq.) e do contorno (dir.)
ESQ=[(128,302),(130,270),(136,242),(147,218),(160,201),(171,191)]; AE=20
DIR=[(209,187),(211,164),(216,143),(225,124),(236,109),(246,100)]; AD=17
al=np.maximum(curva(sh,'Clínica Médici',SEU,base(ESQ,AE),AE,traco=.02),curva(sh,'Clínica Médici',SEU,base(DIR,AD),AD,traco=.02))
al*=(o[...,1]-o[...,0]>60); cola(o,nd.gaussian_filter(al,.35),(255,255,255)); salva(n,o)
# comparacao
org=Image.open(B/'ref_nomes/png/gui__gs4__08_thumbnail__evidence__it0017_iml3.en.png').convert('RGB'); nov=Image.open(SAI/f'{n}.png').convert('RGB')
cx=(90,70,300,330); w,h=cx[2]-cx[0],cx[3]-cx[1]; c=Image.new('RGB',(w*2+6,h),(255,0,0)); c.paste(org.crop(cx),(0,0)); c.paste(nov.crop(cx),(w+6,0))
c.resize((c.width*4,c.height*4),Image.LANCZOS).save(B/'ref_nomes/chinelo_cmp.png'); print('ok')
