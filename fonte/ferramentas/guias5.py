# telas de tutorial (AA5): troca o texto inglês pelas mesmas falas ja traduzidas no jogo
from fundo7 import *
from poster5 import g_
from itens5 import larg
import sys
from pathlib import Path as _P
FT=_P('../fontes'); SR=FT/'fot-modeminalargepro-r.otf'; SM=FT/'fot-modeminalargepro-m.otf'; RO=FT/'fot-rodincattleyapro-b.otf'; UD=FT/'fot-udkakugo_smallpr6-m.otf'
def bloco(a,o,n,it):
    """it: caixa do texto velho, linhas [(texto,x,base)], cap, fonte, claro?, ancora e|c, larg max"""
    box,L,cap,f,claro,al,mw=it; sh=a.shape; r=caixa(sh,box); y0,y1,x0,x1=box[1],box[3],box[0],box[2]; q=o[y0:y1,x0:x1,:3]; bg=np.stack([nd.median_filter(q[...,c],(31,31)) for c in range(3)],-1); dif=(lum(q)-lum(bg))*(1 if claro else -1); th=max(7,dif.max()*.13); ink=dif>max(th*2,dif.max()*.72); cor=np.median(q[ink],0)
    t=np.zeros(sh[:2],bool); t[y0:y1,x0:x1]=nd.binary_dilation(dif>th,iterations=2); t&=r; preenche(a,t); return cor
def texto_(a,it,cor):
    box,L,cap,f,claro,al,mw=it; sh=a.shape; M=np.zeros(sh[:2])
    for tx,x,b in L:
        w=larg(tx,f,cap); w=min(w,mw) if mw else w; x0=x-w/2 if al=='c' else x; M=np.maximum(M,linha(sh,tx,f,(x0,b),(x0+w,b),cap))
    cola(a,M,cor)
def faz(n,itens,extra=None):
    a=en(n); o=a.copy(); C=[bloco(a,o,n,i) for i in itens]; g_(a,(0,0,a.shape[1],a.shape[0]))
    for i,c in zip(itens,C): texto_(a,i,c)
    if extra: extra(a,o)
    sal(n,a)
KT=FT/'fot-kafutechnostd-e.otf'
def humor(a,o,caixas,L,cap):
    """texto da matriz de humor: letra tecnica clara com brilho azul"""
    sh=a.shape; C=[]
    for b in caixas:
        x0,y0,x1,y1=b; q=o[y0:y1,x0:x1,:3]; bg=np.stack([nd.median_filter(q[...,c],(41,41)) for c in range(3)],-1); d_=(q-bg)[...,2]*.5+(q-bg)[...,1]*.5; t=np.zeros(sh[:2],bool); t[y0:y1,x0:x1]=nd.binary_dilation(d_>14,iterations=3); preenche(a,t); C.append((np.percentile(q[d_>np.percentile(d_,96)],60,axis=0)))
    M=np.zeros(sh[:2])
    for tx,x,b in L: w=larg(tx,KT,cap); M=np.maximum(M,linha(sh,tx,KT,(x,b),(x+w,b),cap,traco=.02))
    c=np.mean(C,0); h=np.clip(nd.gaussian_filter(M,3)*1.5,0,1)*.75; cola(a,h,c*np.array((.25,.6,.85))); cola(a,M,np.clip(c*1.1,0,255))
def g1():
    I=[]
    for k in (0,625,1250):
        I+=[((74+k,272,552+k,295),[('NOME DA BOMBA: HH-3000',76+k,288)],12.6,SR,True,'e',470),((74+k,297,552+k,317),[('ACIONADA POR TIMER OU CONTROLE REMOTO',76+k,312)],12.6,SR,True,'e',470),((82+k,240,182+k,261),[('Tonador',87+k,257)],10.5,SR,True,'e',None)]
    I+=[((74,632,560,652),[('NOME DA BOMBA: HH-3000',76,645)],12.6,SR,True,'e',470),((74,655,560,673),[('ACIONADA POR TIMER OU CONTROLE REMOTO',76,669)],12.6,SR,True,'e',470),((82,600,182,618),[('Tonador',87,613)],10.5,SR,True,'e',None)]
    for k,y,d3 in ((0,420,['É o meu broche, essencial.','Prova da minha profissão.']),(624,778,['Meu querido broche de advogado.','É só colocar que eu me sinto','... pronto.'])):
        I+=[((234+k,y-16,500+k,y+6),[('Broche de Advogado',238+k,y)],12.2,SR,True,'e',None),((234+k,y+11,500+k,y+(60 if len(d3)>2 else 43)),[(t,238+k,y+22+16*i) for i,t in enumerate(d3)],7.4,SR,False,'e',None)]
    I+=[((432,746,504,758),[('Resumo do Caso',467,755)],6.6,SR,False,'c',66),((112,770,500,789),[('Assassinato do Vereador Kyubi',117,784)],11.4,SR,False,'e',None),((164,803,420,815),[('Ir encontrar o cliente.',168,812)],6.8,SM,False,'e',None),((72,988,560,1008),[('Ah, é? Parece prático.',76,1002)],12.6,SR,True,'e',None),((696,988,1184,1008),[('Ah, é? Parece prático.',700,1002)],12.6,SR,True,'e',None)]
    I+=[((1370,852,1740,876),[('A volta de Tenma Taro',1555,871)],12.4,SR,False,'c',None),((1370,909,1740,934),[('Por que a fusão?',1555,928)],12.4,SR,False,'c',None)]
    faz('guide_sce0_sce1',I,lambda a,o:humor(a,o,((775,494,985,524),(812,538,1110,570)),[('Caíram em cima',783,514),('de mim... *cof, cof*',826,558)],14.5))
def g2():
    I=[((150,108,500,134),[('Buraco de bala no local',312,125)],13.2,SR,False,'c',None),((150,164,500,191),[('Dados das digitais',312,182)],13.2,SR,False,'c',None),((160,221,500,247),[('O que você não pode dizer',312,238)],13.2,SR,False,'c',None)]
    I+=[((432,389,504,401),[('Resumo do Caso',467,398)],6.6,SR,False,'c',66),((112,413,500,432),[('Aquário Vento em Popa - A Morte do Dono',117,427)],11.4,SR,False,'e',378),((164,446,420,458),[('Vasculhar a cena do crime.',168,455)],6.8,SM,False,'e',None),((164,482,420,494),[('Procurar a arma do crime.',168,491)],6.8,SM,False,'e',None)]
    for k in (0,624): I+=[((72+k,630,570+k,650),[('Boa ideia! Vou anotar também. Quando',76+k,645)],12.2,SR,True,'e',480),((72+k,653,570+k,674),[('a gente travar, é só olhar as anotações!',76+k,668)],12.2,SR,True,'e',480)]
    k,y=624,420; I+=[((234+k,y-16,500+k,y+6),[('Broche de Advogado',238+k,y)],12.2,SR,True,'e',None),((234+k,y+11,500+k,y+43),[('É o meu broche, essencial.',238+k,443),('Prova da minha profissão.',238+k,459)],7.4,SR,False,'e',None)]
    I+=[((150,881,500,903),[('Relação com o Rimas',311,896)],12.6,SR,False,'c',None)]
    I+=[((1605,844,1705,861),[('Plateia',1654,857)],10,UD,True,'c',None),((1420,1022,1690,1041),[('O que causa raiva e tristeza?',1554,1036)],10,UD,True,'c',None)]
    faz('guide_sce2',I,lambda a,o:humor(a,o,((775,770,910,802),(866,812,1070,844),(806,942,1090,976),(925,984,1060,1014)),[('Eu ainda',783,792),('lembro bem',877,834),('dos gritos da',817,965),('plateia...',937,1006)],14.5))
D={'1':g1,'2':g2}
if __name__=='__main__': D[sys.argv[1]]()
