# AA4: resto dos letreiros da barraca (SAL, SOPA, cardapio, fita) e da rua da clinica. Parte da versao ja traduzida em base4/
from cen4c import *
B4=SAI.parent/'base4'
def b0(n): return np.array(Image.open(B4/f'{nm(n)}.png').convert('RGBA')).astype(float)
CB=W/'CANDARAB.TTF'; TRB=W/'trebucbd.ttf'
def barraca(n):
    a=b0(n); o=en(n); sh=a.shape; f=lambda x,y:(1130+.7116*x,220+.7116*y)
    # SAL
    d=a.copy(); escuro(d,n,(1185,250,1325,328),claro=True); G=regiao(sh,[(1190,323),(1211,266),(1320,256),(1288,317)])>.5; a[G]=d[G]; liso(a,[(1296,262),(1318,258),(1306,286),(1290,286)],lambda v:v[...,0]>90,2,2); M=[(linha(sh,'SAL',CB,(1206,319),(1272,311),42,.03,0,.32),(243,240,224))]
    # SOPA: troca o U pelo P
    D=lg(n,'de'); m=nd.gaussian_filter(caixa(sh,(1246,8,1345,65))*1.,.8)[...,None]; a[...,:3]=a[...,:3]*(1-m)+D[...,:3]*m
    # cardapio
    g=lambda x,y:(1540+x*.4379,520+y*.4379); q=[g(*p) for p in [(45,28),(196,25),(205,215),(45,222)]]; C=regiao(sh,q); liso(a,q,lambda v:v@[.299,.587,.114]<158,2,2); restos(a,q,25,4); m_=np.zeros(sh[:2])
    for t,x0,y0,x1,y1,h in [('Menu',50,63,98,60,23),('- Lámen',56,99,168,96,19),('- Lámen',56,135,168,132,19),('- Lámen',56,167,168,164,19),('- Onigiri',56,205,180,200,19)]: m_=np.maximum(m_,linha(sh,t,W/'arial.ttf',g(x0,y0),g(x1,y1),h*.4379))
    M.append((nd.gaussian_filter(m_,.55)*.8,(118,138,142)))
    # fita da policia
    h=lambda x,y:(560+.602*x,360+.602*(y-735)); am=[[h(*p) for p in P_] for P_ in ([(52,1090),(66,880),(78,830),(95,793),(140,772),(188,768),(182,790),(150,797),(118,815),(103,850),(96,980),(78,1100)],[(48,1240),(53,1080),(80,1080),(76,1235)],[(108,1108),(235,1112),(232,1160),(108,1150)],[(118,1268),(118,1240),(275,1060),(296,1085),(290,1110),(145,1265)])]
    red=lambda v:(v[...,1]<v[...,0]*.86)&(v[...,0]>130)
    ye=(a[...,0]>150)&(a[...,1]>150)&(a[...,2]<150)&(a[...,0]-a[...,2]>60); y0,y1,x0,x1=360,720,560,780; w=np.s_[y0:y1,x0:x1]; Rq=np.max([regiao(sh,q) for q in am],0)>0; rd=red(a)&(a[...,2]<140)&Rq; fit=nd.binary_closing((ye|rd)[w],iterations=3); T=nd.binary_dilation(rd[w],iterations=2)&fit&Rq[w]; ok=(ye[w]&~T)*1.
    for c in range(3): v=a[w][...,c]; g_=nd.gaussian_filter(v*ok,2.5)/np.maximum(nd.gaussian_filter(ok,2.5),1e-4); v[T]=g_[T]
    L=[('POLÍCIA',(89.5,982),(98.5,842),18.5),('NÃO',(108,826),(163,788),18),('PASSE',(73,1216),(78,1085),19),('POLÍC',(116,1147),(214,1156),26),('NÃO ULTRAPA',(136,1260),(294,1090),19)]; m_=np.zeros(sh[:2]); U=np.max([regiao(sh,q) for q in am],0)
    dg=regiao(sh,am[3])
    for t,A,B,c in L: z=linha(sh,t,W/'trebuc.ttf',h(*A),h(*B),c*.602,.02,.02); m_=np.maximum(m_,z*(~dg if t=='POLÍC' else 1))
    y,x=np.mgrid[0:sh[0],0:sh[1]]; amar=(a[...,0]>170)&(a[...,2]<120); M.append((nd.gaussian_filter(m_*U*nd.binary_closing(amar,iterations=2),.5)*.85,(196,84,40)))
    guarda(a)
    for m,c in M: cola(a,m,c)
    sal(n,a)
def rua():
    n='bg000f'; a=b0(n); o=en(n); sh=a.shape; f=lambda x,y:(2.68*x,90+2.68*(y-1500)); f=lambda x,y:(x,y)
    c=en(n); reg=(100,105,900,262); d=a.copy(); escuro(d,n,reg,claro=True); a[105:262,100:900]=d[105:262,100:900]; liso(a,(100,115,900,250),lambda v:(v[...,0]>v[...,1]*1.05)|(v[...,0]>105),3,3)
    M=[]; am,vm=np.median(o[(o[...,0]>200)&(o[...,2]<120)&caixa(sh,(110,140,440,235))][:,:3],0),np.median(o[(o[...,0]>170)&(o[...,1]<80)&caixa(sh,(480,130,900,240))][:,:3],0); print(am,vm)
    M.append((linha(sh,'OFERTA!',CB,(118,228),(436,223),80,.02,.01),am)); T=W/'CANDARAB.TTF'
    M+=[(linha(sh,'Três',T,(490,168),(590,167),40,.02),vm),(linha(sh,'injeções',T,(606,167),(790,166),40,.02),am),(linha(sh,'pelo preço de',T,(490,228),(748,228),38,.02),am),(linha(sh,'uma!',T,(764,228),(872,229),38,.02),vm)]
    # placa de madeira
    r=(2185,752,2312,868); d=a.copy(); escuro(d,n,r,claro=False); a[752:868,2185:2312]=d[752:868,2185:2312]
    tb=np.maximum(linha(sh,'Salvem',W/'comicbd.ttf',(2192,803),(2296,784),32),linha(sh,'a luz!',W/'comicbd.ttf',(2208,850),(2288,835),32)); M.append((nd.gaussian_filter(tb,.7)*.93,(44,40,44)))
    # carro
    r=[(298,892),(298,942),(438,914),(438,862)]; liso(a,r,lambda v:v@[.299,.587,.114]<172,3,3); M.append((nd.gaussian_filter(linha(sh,'POLÍCIA',TRB,(306,936),(432,908.5),26,.03,-.0),.6)*.9,(92,96,100)))
    guarda(a)
    for m,k in M: cola(a,m,k)
    sal(n,a)
if __name__=='__main__':
    for x in sys.argv[1:]: rua() if x=='rua' else barraca(x)
