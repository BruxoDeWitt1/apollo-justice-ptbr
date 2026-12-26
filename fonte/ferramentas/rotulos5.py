# troca rotulos de plantas e mapas do AA5. R(nome,[(caixa,[linhas],opcoes)])
import os,sys,json
from pinta import *
from ver import acha
SEU5=F/'fot-seuratpron-m.otf'
def nome(n): return acha(n).stem
def desenha(sh,linhas,c,cap,maxw,fonte=SEU5,ang=0,entre=1.72,traco=0.,alin='c',cis=0,esp=0,wx=1.):
    """linhas centradas em c, altura de maiuscula cap, reduzida para caber em maxw; ang graus (sentido horario)"""
    f=ImageFont.truetype(str(fonte),200); H=-f.getbbox('H',anchor='ls')[1]; w=max(f.getlength(t)+esp*200*len(t) for t in linhas)*cap/H*wx; k=min(1,maxw/w); cap*=k if k>.75 else 1; kx=1 if k>.75 else k
    t=np.deg2rad(ang); e=np.array([np.cos(t),np.sin(t)]); d=np.array([-np.sin(t),np.cos(t)]); al=np.zeros(sh[:2]); n=len(linhas); r=int(w*k/2*(1 if alin=='c' else 2)+cap*(n*entre+1)+20); X0,Y0=max(0,int(c[0])-r),max(0,int(c[1])-r); X1,Y1=min(sh[1],int(c[0])+r),min(sh[0],int(c[1])+r); V=al[Y0:Y1,X0:X1]; c=(c[0]-X0,c[1]-Y0)
    for i,x in enumerate(linhas):
        L=(f.getlength(x)+esp*200*len(x))*cap/H*kx*wx; O=np.array(c,float)+d*((i-(n-1)/2)*cap*entre+cap/2)-(e*L/2 if alin=='c' else 0); V[...]=np.maximum(V,linha(V.shape,x,fonte,O,O+e*L,cap,esp=esp,traco=traco,cis=cis))
    return al
def R(n,itens,fonte=SEU5,grava=True,a=None):
    a=abre(nome(n)) if a is None else a
    for it in itens:
        b,ls,o=(list(it)+[{}])[:3]; o=dict(o); sh=a.shape; x0,y0,x1,y1=b; reg=caixa(sh,b) if 'poli' not in o else poli(sh,o.pop('poli'))
        claro=o.pop('claro',False); thr=o.pop('thr',.62); dl=o.pop('d',4); L=lum(a); op=reg&(a[...,3]>128)
        cap=o.pop('cap',None) or (.80*(y1-y0)/max(1,o.pop('n0',len(ls)))*(.72 if len(ls)>1 or o.get('n0') else .80)); o.pop('n0',0); maxw=o.pop('w',(x1-x0)*1.02); c=o.pop('c',((x0+x1)/2,(y0+y1)/2)); alfa=o.pop('alfa',1); cor=o.pop('cor',None); blur=o.pop('blur',0)
        if o.pop('vazio',False): # texto sobre transparencia
            v=a[y0:y1,x0:x1]; k=v[...,3]>200; cor=np.median(v[k][:,:3],0) if cor is None else cor; v[...,3]=0; al=desenha(sh,ls,c,cap,maxw,**{'fonte':fonte,**o}); m=al>0; a[m,:3]=cor; a[...,3]=np.maximum(a[...,3],al*255*alfa); continue
        med=np.median(L[op]); t=(lambda z:lum(z)>med+thr*(255-med)*.6) if claro else (lambda z:lum(z)<med*thr)
        tt=t(a)&reg
        if o.pop('verm',False): tt=reg&(a[...,1]<a[...,0]*.35); t=lambda z:tt
        if not o.pop('tudo',False): # nao apaga traços que saem da caixa (paredes etc.)
            lb,_=nd.label(tt,np.ones((3,3))); fora=np.unique(lb[tt&~nd.binary_erosion(reg)]); tt=tt&~np.isin(lb,fora[fora>0])
        if cor is None: q=L[tt]; cor=np.median(a[tt][(q>=np.percentile(q,70)) if claro else (q<=np.percentile(q,30))][:,:3],0) if tt.any() else (30,20,15)
        ys,xs=np.nonzero(reg); J=(slice(max(0,ys.min()-30),ys.max()+31),slice(max(0,xs.min()-30),xs.max()+31)); p=a[J]; pr=reg[J]; pt=tt[J]
        tex=p[...,:3].copy(); p=limpa(p,pr,lambda z:pt,None,dl); m=nd.binary_dilation(pt,iterations=dl)
        g=np.random.RandomState(1).normal(0,1,p.shape[:2]); r=tex-nd.gaussian_filter(tex,(3,3,0)); po=pr&~m; s_=r[po].std() if po.sum()>50 else 0; p[m,:3]+=(nd.gaussian_filter(g,.8)[m]*min(s_,4)*1.5)[:,None]; a=a.copy(); a[J]=p
        al=desenha(sh,ls,c,cap,maxw,**{'fonte':fonte,**o}); al=nd.gaussian_filter(al,blur) if blur else al; cola(a,al*alfa,cor)
    if grava: salva(nome(n),a)
    return a
SC=['Sala de','Controle']; SE1=['Sala de','Embarque 1']; CP=['Corredor da','Plataforma 1']
def plantas():
    R('event0_06_0',[((690,1205,945,1310),['MALETA'],{'cap':56})])
    CF=['Câmara','Proibida']
    R('event1_05_0',[((1115,85,1515,245),CF),((1055,490,1580,580),['Sala da Raposa'],{'cap':50}),((400,915,618,968),['Vestíbulo'],{'cap':36}),((305,1360,580,1435),['Duto de Ar'],{'cap':42}),((1235,1775,1625,1930),CF)])
    R('event1_09_0',[((855,570,1245,700),['Vestíbulo'],{'cap':82,'w':560}),((1310,320,1660,388),['Escritório'],{'cap':44}),((1395,392,1575,447),['do Caseiro'],{'cap':44,'w':262,'c':(1515,425)})])
    R('event2_02_1',[((1355,500,1605,592),['Preparo','da Comida'],{'cap':32}),((1685,500,1840,592),['Sala de','Descanso'],{'cap':31,'w':185}),((1405,695,1850,765),['Corredor dos Func.'],{'cap':40,'w':440}),((345,1395,520,1525),['Sala dos','Funcionários'],{'cap':40,'w':290,'c':(490,1460)})])
    R('event2_17_0',[((258,480,614,565),['Piscina','da Orca'],{'cap':48}),((1058-10,480,1437,565),['Piscina','do Show'],{'cap':48})])
    R('event3_08_0',[((165,228,410,365),['Auditório'],{'cap':46}),((1015,292,1245,412),['Sala de','Espera'],{'cap':40}),((1362,255,1672,325),['Sala de Arte'],{'cap':46}),((968,520,1168,595),['Palco'],{'cap':48}),((1490,893,1935,965),['Campo de Arco'],{'cap':45})])
    R('event3_08_1',[((187,215,442,350),['Auditório'],{'cap':48}),((1030,615,1238,695),['Palco'],{'cap':50})])
    R('event3_08_2',[((1388,558,1864,722),['Área de','Manutenção'],{'cap':54}),((1330,1325,1640,1435),['Palco'],{'cap':74})])
    R('event3_17_0',[((1490,70,1808,140),['Sala de Arte'],{'cap':44,'thr':.45}),((910,250,1166,330),['Palco'],{'cap':52,'thr':.45})])
    PR=['(Prof. Meyos)']
    R('event3_18_0',[((884,175,1151,250),['Tela'],{'cap':50}),((1222,115,1437,303),['Sala de','Áudio'],{'cap':44}),((470,585,857,660),['Acusação'],{'cap':48}),((1201,585,1485,660),['Defesa'],{'cap':48}),((47,1290,410,1360),['Professores'],{'cap':46}),((88,1385,475,1455),PR,{'cap':46}),((681,1285,1043,1355),['Professores'],{'cap':46}),((623,1380,1012,1455),['(Prof.ª Corte)'],{'cap':46}),((1134,1155,1439,1280),['Saída de','Emergência'],{'cap':42,'w':280})])
    g={'thr':.86,'cap':29,'d':3}
    R('event4_02_0',[((209,125,690,195),['Plataforma 1'],{'cap':50}),((1121,40,1585,110),['Prédio Principal'],{'cap':50}),((526,238,662,330),['Nível','Superior'],g),((580,340,735,390),['Escada'],{'cap':33}),((526,493,662,582),['Nível','Médio'],g),((526,776,662,868),['Nível','Inferior'],g),((805,540,1130,645),CP,{'cap':37}),((1324,562,1553,628),['Embarque'],{'cap':44,'w':250}),((1321,956,1553,1020),['Abrigo'],{'cap':44}),((921,1075,1463,1145),['Museu Espacial'],{'cap':50}),((722,1165,944,1268),['Lab. de','Robótica'],{'cap':38}),((1043,1155,1266,1258),['Corredor','do Museu'],{'cap':38})])
    R('event4_07_0',[((1460,118,1746,282),SC,{'cap':58}),((926,412,1280,572),SE1,{'cap':58}),((258,597,661,722),CP,{'cap':45}),((1478,668,1708,720),['Elevadores'],{'cap':33,'w':205}),((141,1283,598,1412),['Corredor do','Museu Espacial'],{'cap':38,'entre':1.5})])
    p={'cap':25}; v={'vazio':1,'ang':90,'cap':36,'thr':.8}
    R('event4_09_0',[((733,150,1126,205),['Às Plataformas'],{'cap':37,'tudo':1}),((864,246,988,318),SC,{'cap':24}),((690,372,858,448),SE1,p),((992,372,1164,448),['Sala de','Embarque 2'],p),((1074,1048,1290,1158),SC,{'cap':42}),((762,1298,1040,1410),SE1,{'cap':42}),((1326,1298,1608,1410),['Sala de','Embarque 2'],{'cap':42}),((253,1400,505,1540),['Plataforma','1'],{'cap':50,'thr':.8,'w':310}),((1900,922,2012,1108),['Plataforma','1'],{**v,'w':182}),((1900,1132,2012,1348),['Museu','Espacial'],{**v,'w':205})])
    R('event4_42_0',[((834,248,1195,412),['Lab. de','Robótica'],{'cap':60}),((1299,248,1563,412),['Lab. de','Psicologia'],{'cap':52,'w':262}),((1210,942,1512,1008),['Elevadores'],{'cap':42,'w':272})])
    R('event4_10_0',[((259,606,531,768),['Plataforma','1'],{'cap':48,'w':300}),((1536,588,1849,748),['Museu','Espacial'],{'cap':54}),((448,180,1263,262),['Centro Espacial Cosmos'],{'cap':52,'claro':1,'w':900,'thr':.45,'c':(895,221)})])
    R('event4_58_0',[((1528,218,1792,368),SC,{'cap':52}),((977,490,1315,644),SE1,{'cap':52}),((254,702,701,850),CP,{'cap':48}),((1524,770,1772,826),['Elevadores'],{'cap':36,'w':228})])
if __name__=='__main__': plantas()
