# telas de tutorial do AA6 e placa do mirante
from guias5 import *; from teatro6 import troca,rec
SY=FT/'linotypesyntaxlttrpro-md.otf'
def sentido(a,o,cx,tex,ct,te):
    """apaga a palavra do quadro e cola a mesma arte ja traduzida (sprite), com a luz da tela escurecida"""
    d_=nd.binary_dilation((np.abs(lum(o)-nd.median_filter(lum(o),41))>9)&caixa(a.shape,cx),iterations=3)&caixa(a.shape,cx); a,_=(preenche(a,d_),0) if 0 else (a,0); preenche(a,d_)
    s=ab(tex); e=en(tex); x0,y0,x1,y1=ct; sp=s[y0:y1,x0:x1]; ep=e[y0:y1,x0:x1]; yy,xx=np.where(ep[...,3]>60); ys,xs=np.where(sp[...,3]>60); k=te/(xx.max()-xx.min()); sp=sp[ys.min():ys.max()+1,xs.min():xs.max()+1].astype(np.float32); w=int(sp.shape[1]*k); h=int(sp.shape[0]*k)
    sp=cv2.resize(np.dstack([sp[...,:3]*sp[...,3:]/255,sp[...,3:]]),(w,h),interpolation=cv2.INTER_AREA); X=(cx[0]+cx[2])/2; Y=(cx[1]+cx[3])/2; X,Y=int(X-w/2),int(Y-h/2); A=sp[...,3:]/255; q=a[Y:Y+h,X:X+w,:3].astype(float); a[Y:Y+h,X:X+w,:3]=np.clip(q*(1-A)+sp[...,:3]*.5,0,255)
def g1():
    I=[((168,258,458,309),[('O acusado golpeou a cabeça da vítima com',312,276.5),('o que quer que estivesse segurando!',312,300)],9.6,SY,False,'c',300)]
    I+=[((234,404,500,426),[('Broche de Advogado',238,420)],12.2,SR,True,'e',None),((234,431,500,463),[('Meu querido broche de advogada.',238,443),('Com ele, fico pronta para tudo!',238,459)],7.4,SR,False,'e',None)]
    k=624; I+=[((432+k,389,504+k,401),[('Resumo do Caso',467+k,398)],6.6,SR,False,'c',66),((108+k,411,500+k,432),[('Teatro Penrose - Morte de um Mágico',113+k,427)],11.4,SR,False,'e',378),((160+k,446,425+k,458),[('Falar com a Trucy no centro de detenção.',166+k,455)],6.8,SM,False,'e',None)]
    I+=[((190,822,440,848),[('O incidente',312,840)],11.6,SR,False,'c',None),((190,879,440,905),[('O truque de mágica',312,897)],11.6,SR,False,'c',None),((190,936,440,962),[('O Grande Mr. Ério',312,954)],11.6,SR,False,'c',None)]
    for k in (0,624): I+=[((656+k,735,738+k,758),[('Aplicar pó',697+k,751.5)],9.6,KT,True,'c',72)]
    for x,y in ((936,1392),(1560,1392),(312,1751),(936,1751)): I+=[((x-150,y-12,x+150,y+5),[('O que há de diferente entre os dois vídeos?',x,y)],8,SR,True,'c',None)]
    def ex(a,o):
        humor(a,o,((180,1126,375,1158),(300,1168,450,1200),(335,1296,485,1330),(240,1340,395,1373)),[('Acho que foi a Trucy',178,1151),('mesmo',330,1193),('quem matou',345,1322),('o Mr. Ério...',250,1365)],14.5)
        T='image00_sense'; sentido(a,o,(143,80,266,118),T,(0,0,1024,250),118); sentido(a,o,(358,42,460,86),T,(0,270,1024,745),92); sentido(a,o,(330,163,492,211),T,(0,760,1024,1024),150)
    faz('guide_sce0_sce1',I,ex)
def g2():
    I=[((160,158,480,187),[('Kohnfi Em\'mim',312,178)],12.4,SR,False,'c',None),((160,877,480,907),[('O que viu no dirigível',312,897)],12.4,SR,False,'c',None)]
    for k,y in ((624,0),(1248,0),(0,359),(624,359)): I+=[((133+k,264+y,515+k,306+y),[('...ouviu os passos da acusada se aproximando',138+k,277+y),('e sentiu o cheiro do incenso em seu manto.',138+k,300.5+y)],9.6,SY,False,'e',375)]
    def ex(a,o):
        T='gs6_moorage01_bm_nomip'; E,B=en(T),ab(T); cs=(1050,290,1420,580)
        try: H=acha(rec(E,cs),o,cs,(320,735,545,905),np.arange(.3,.52,.01),True); a[...]=troca(a,rec(E,cs),rec(B,cs),H)
        except Exception as e: print('dirigivel',e)
    faz('guide_sce2_ex0',I,ex)
def placa():
    n='bg0513_02_bm_nomip'; a=en(n); sh=a.shape; r=pol(a,[(70,1360),(180,1321),(180,1387),(70,1420)]); am=nd.binary_dilation((a[...,0]-a[...,2]>42),iterations=1); v=lum(a); z=nd.binary_dilation(r&(v>95)&~am,iterations=4)&r&~am; preenche(a,z); guarda(a)
    M=emquad(sh,'MIRANTE',W/'BOOKOSBI.TTF',[(73,1373),(192,1336),(192,1364.5),(73,1401.5)],traco=.02,esp=.02); cola(a,borda(M,2.2),(10,12,14)); cola(a,M,(250,250,248)); sal(n,a)
if __name__=='__main__': {'1':g1,'2':g2,'placa':placa}[sys.argv[1]]()
