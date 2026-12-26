# manchetes, cartazes, crachas e bonés do AA5
from provas5 import *
from rotulos5 import *
TB=W/'timesbd.ttf'; T_=W/'times.ttf'; AB=W/'arialbd.ttf'; AR=W/'arial.ttf'
def arco(a,txt,pos,cap,fonte,cor,esp=0.,traco=0.):
    """pos(s)->(x,y,ang graus): linha de base por comprimento s; letra por letra"""
    f=ImageFont.truetype(str(fonte),200); H=-f.getbbox('H',anchor='ls')[1]; k=cap/H; s=0; al=np.zeros(a.shape[:2])
    for ch in txt:
        w=f.getlength(ch)*k
        if ch!=' ':
            x,y,an=pos(s+w/2); t=np.deg2rad(an); e=np.array([np.cos(t),np.sin(t)]); O=np.array([x,y])-e*w/2; al=np.maximum(al,linha(a.shape,ch,fonte,O,O+e*w,cap,traco=traco))
        s+=w+esp*cap
    cola(a,al,cor); return s
def comp(txt,cap,fonte,esp): f=ImageFont.truetype(str(fonte),200); return f.getlength(txt)*cap/-f.getbbox('H',anchor='ls')[1]+esp*cap*(len(txt)-1)
def circ(c,r,meio,total): # texto por baixo do circulo, pes para fora
    def p(s): g=np.deg2rad(meio)+(total/2-s)/r; return c[0]+r*np.cos(g),c[1]+r*np.sin(g),np.rad2deg(g)-90
    return p
def setor(sh,c,r0,r1,a0,a1): Y,X=np.mgrid[:sh[0],:sh[1]]; d=np.hypot(X-c[0],Y-c[1]); g=np.rad2deg(np.arctan2(Y-c[1],X-c[0]))%360; return (d>r0)&(d<r1)&(g>a0)&(g<a1)
def jornais():
    R('event0_01_0',[((1075,640,1310,765),['Culpado!'],{'cap':66,'w':205,'ang':-8,'c':(1192,708),'fonte':SP,'d':5,'traco':.04,'tudo':1,'thr':.6})])
    R('event3_12_0',[((735,355,1025,480),['Outubro'],{'cap':52,'w':280,'ang':-12,'c':(880,420),'fonte':INK,'traco':.05,'d':4,'thr':.55}),((770,460,1105,612),['Heitor 120'],{'cap':52,'w':330,'ang':-12,'c':(940,535),'fonte':INK,'traco':.05,'d':4,'thr':.55})])
    R('event1_10_0',[((170,172,1950,398),['Tenma Taro: Será Real Mesmo?'],{'cap':150,'w':1740,'wx':.6,'c':(1060,280),'fonte':T_,'d':4,'traco':.02}),((160,398,1955,458),['Vulto alado semelhante a Tenma Taro é fotografado às 15:40 perto do Vale das Nove Caudas.'],{'cap':30,'w':1760,'c':(1060,428),'fonte':T_,'d':3})])
    R('event4_16_0',[((165,120,1625,245),['Lançamento do HAT-1 Iminente'],{'cap':74,'w':1430,'c':(893,186),'fonte':TB,'d':4})])
    a=R('event3_07_0',[((168,165,512,232),['Simulação'],{'cap':38,'alin':'e','c':(182,202),'fonte':T_,'d':3,'traco':.03,'tudo':1}),((168,235,905,415),['Um Cancelamento','sem Cerimônia!'],{'cap':56,'w':700,'alin':'e','c':(182,322),'fonte':TB,'d':3,'entre':1.5})],grava=False)
    g=np.deg2rad(35); pts=[]
    for i in range(24):
        t=np.pi*i/12; q=(1. if i%2 else 1.2); u,v=205*q*np.cos(t),126*q*np.sin(t); pts.append((1028+u*np.cos(g)-v*np.sin(g),515+u*np.sin(g)+v*np.cos(g)))
    m=poli(a.shape,pts); b=nd.binary_dilation(m,iterations=5); cola(a,nd.gaussian_filter(b.astype(float),.8),(15,15,20)); cola(a,nd.gaussian_filter(m.astype(float),.8),(92,122,208))
    al=desenha(a.shape,['Protesto!'],(1028,515),62,330,fonte=W/'georgiaz.ttf',ang=35); cola(a,np.clip(nd.gaussian_filter(nd.binary_dilation(al>.5,iterations=7).astype(float),1),0,1),(250,250,255)); cola(a,al,(0,62,165)); salva(nome('event3_07_0'),a)
    for n,po,c,cap,w,an in (('event3_03_0',[(361,494),(1318,165),(1340,225),(1335,505),(642,736),(576,615),(375,590)],[(858,366),(915,480),(980,596)],68,960,-20.7),('item3_04_0',[(52,185),(488,38),(495,190),(180,295),(150,240),(62,225)],[(278,127),(306,178),(336,232)],30,430,-19)):
        x=[p[0] for p in po]; y=[p[1] for p in po]; bx=(min(x),min(y),max(x),max(y)); a=R(n,[(bx,[''],{'poli':po,'cap':10,'thr':.68,'d':4 if cap>40 else 3})],grava=False) if False else abre(nome(n))
        reg=nd.binary_dilation(poli(a.shape,po),iterations=28 if cap>40 else 13); L=lum(a); med=np.median(L[reg]); q=61 if cap>40 else 29; loc=nd.uniform_filter(nd.grey_closing(L,(q,q)),q//3); tt=reg&((L<loc*.68)|((a[...,0]-a[...,1]>45)&(a[...,0]-a[...,2]>25)&(L>60))); lb,_=nd.label(tt,np.ones((3,3))); fo=np.unique(lb[tt&~nd.binary_erosion(reg)]); tt&=~np.isin(lb,fo[fo>0]); cor=np.percentile(a[tt][:,:3],25,axis=0); a=limpa(a,reg,lambda z:tt,None,7 if cap>40 else 4)
        ls=['Declaração de Amor','Pendente Abala','o Campus!']; f=ImageFont.truetype(str(TB),200); H=-f.getbbox('H',anchor='ls')[1]; k=min(cap/H,w/f.getlength(ls[0])); t=np.deg2rad(an); e=np.array([np.cos(t),np.sin(t)]); d=np.array([-e[1],e[0]])
        for s_,ct in zip(ls,c):
            Lg=f.getlength(s_)*k; O=np.array(ct,float)+d*k*H/2-e*Lg/2
            for tx,co in ((('Declaração de ',cor),('Amor',(178,62,72))) if 'Amor' in s_ else ((s_,cor),)): q=f.getlength(tx)*k; cola(a,linha(a.shape,tx,TB,O,O+e*q,k*H),co); O=O+e*q
        salva(nome(n),a)
    a=abre(nome('event2_11_0')); sh=a.shape; po=[(905,110),(1130,135),(1400,235),(1800,455),(1780,540),(1560,400),(1340,290),(1120,215),(890,190)]; reg=poli(sh,po); reg=nd.binary_dilation(reg,iterations=22); tt=reg&(lum(a)>105); lb,_=nd.label(tt); fo=np.unique(lb[tt&~nd.binary_erosion(reg)]); tt&=~np.isin(lb,fo[fo>0]); a=limpa(a,reg,lambda z:tt,None,4)
    X=np.array([937,1140,1352,1560,1771.]); Y=np.array([182,222,292,385,505.]); cf=np.polyfit(X,Y,3); xs=np.arange(930,1800.); ys=np.polyval(cf,xs); ss=np.r_[0,np.cumsum(np.hypot(np.diff(xs),np.diff(ys)))]
    tx='Orca Mata Treinadora!'; cp=54; ep=.06; off=max(0,(ss[-25]-comp(tx,cp,T_,ep))/2)
    arco(a,tx,lambda s:(lambda x:(x,np.polyval(cf,x),np.rad2deg(np.arctan(np.polyval(np.polyder(cf),x)))))(np.interp(s+off,ss,xs)),cp,T_,(238,238,232),ep,.02)
    salva(nome('event2_11_0'),a)
    R('event2_11_0',[((600,1035,935,1205),['Uma baleia assassina'],{'poli':[(605,1040),(760,1050),(935,1140),(925,1205),(740,1140),(605,1100)],'cap':30,'w':318,'ang':18,'c':(770,1125),'fonte':T_,'d':4,'thr':.6})],a=a)
def cartazes():
    for n in ('bg0200_07_bm_nomip','bg0201_07_bm_nomip'):
        it=[]
        for y,pr,no in ((0,'PROCURADA','Sasha Buccaneri'),(351,'PROCURADO','Marlon Rimas')):
            it+=[((32,350+y,226,396+y),[pr],{'cap':27,'w':190,'fonte':TB,'d':3}),((44,552+y,212,584+y),[no],{'cap':19,'w':172,'fonte':AR,'traco':.03,'d':2}),((66,610+y,184,644+y),['Recompensa'],{'cap':18,'w':150,'fonte':TB,'d':2})]
        it+=[((285,312,478,362),['PERIGO!'],{'cap':30,'fonte':AB,'claro':1,'d':3,'thr':.5}),((262,566,460,589),['Risco de morte ou ferimento grave!'],{'cap':10,'w':238,'fonte':AB,'d':2,'alin':'e','c':(268,578)}),((262,589,510,611),['Operação só por pessoal autorizado!'],{'cap':10,'w':238,'fonte':AB,'d':2,'alin':'e','c':(268,600)})]
        R(n,it)
def personagens():
    R('chr211_body_bm_nomip',[((827,49,932,76),['Ermírio Siri'],{'cap':15,'w':100,'fonte':AR,'d':2}),((880,100,1008,123),['Aquário Vento em Popa'],{'cap':11,'w':122,'fonte':AR,'d':2,'traco':.04})])
    R('chr223_neck_body_bm_nomip',[((342,302,450,327),['Marlon Rimas'],{'cap':15,'w':104,'fonte':AR,'d':2}),((409,354,535,377),['Aquário Vento em Popa'],{'cap':11,'w':122,'fonte':AR,'d':2,'traco':.04})])
    for n in ('chr223_moji_mark_bm_nomip','chr224_moji_mark_bm_nomip'):
        a=abre(nome(n)); Y,X=np.mgrid[:a.shape[0],:a.shape[1]]; b=(caixa(a.shape,(70,700,135,950))|caixa(a.shape,(875,700,950,950))); A=np.c_[X[b],Y[b],np.ones(b.sum())]; m=caixa(a.shape,(125,676,870,974))
        for c in range(3): q=np.linalg.lstsq(A,a[...,c][b],rcond=None)[0]; a[...,c][m]=(q[0]*X+q[1]*Y+q[2])[m]
        cola(a,desenha(a.shape,['Aquário','Vento em Popa'],(500,830),92,690,fonte=AB,entre=1.55),(5,5,5)); salva(nome(n),a)
    a=R('cast223_0',[((270,0,446,130),[''],{'poli':[(275,0),(400,0),(438,36),(434,118),(380,78),(275,52)],'cap':17,'d':3,'tudo':1})],grava=False) if False else abre(nome('cast223_0'))
    reg=poli(a.shape,[(275,0),(420,0),(441,30),(440,80),(429,132),(380,80),(330,62),(275,52)]); al=a[...,3].copy(); a=limpa(a,reg,lambda z:lum(z)<170,None,2); a[...,3]=al
    g=reg&(lum(a)<200); a[g,:3]=(236,234,236); w=reg&(lum(a)>=200); N=nd.gaussian_filter(w.astype(float),7)+1e-6
    for c in range(3): a[...,c][reg]=(nd.gaussian_filter(a[...,c]*w,7)/N)[reg]
    from PIL import ImageDraw
    K=4; im=Image.new('L',(512*K,512*K)); ImageDraw.Draw(im).line([(x*K,y*K) for x,y in ((420,3),(431,12),(439,28),(442,47),(439,86),(429,135),(423,157))],fill=255,width=4*K,joint='curve'); cola(a,np.asarray(im.resize((512,512),Image.LANCZOS))/255.*(al>60),(62,38,18))
    cola(a,desenha(a.shape,['Aquário','Vento em Popa'],(360,43),17,146,fonte=AB,ang=24,entre=1.5),(20,18,22)); salva(nome('cast223_0'),a)
def cosmeticos():
    for n,c,r0,r1,m,cap in (('item1_25_0',(247,262),54,80,84,14),('item1_20_0',(266,241),45,68,88,11.5)):
        a=abre(nome(n)); reg=setor(a.shape,c,r0,r1,m-42,m+(50 if n=='item1_25_0' else 46)); L=lum(a); md=np.median(L[reg]); cor=np.percentile(a[reg&(L<md*.6)][:,:3],30,axis=0); a=limpa(a,reg,lambda z:lum(z)<md*.72,None,2)
        tx="L'Beleza!"; arco(a,tx,circ(c,r1-5,m,comp(tx,cap,AB,.03)),cap,AB,cor,.03)
        if n=='item1_25_0':
            c=(233,274); reg=setor(a.shape,c,82,104,92,180); L=lum(a); md=np.median(L[reg]); a=limpa(a,reg,lambda z:lum(z)>md+45,None,3); tx='Creme p/ Mãos'; arco(a,tx,circ(c,98,133,comp(tx,11,TB,.06)),11,TB,(245,240,255),.06,.02)
        salva(nome(n),a)
if __name__=='__main__':
    for f in (jornais,cartazes,personagens,cosmeticos): f()
