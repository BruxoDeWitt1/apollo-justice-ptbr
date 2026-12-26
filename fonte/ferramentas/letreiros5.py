# letreiros das sinteses do tribunal (combo), lousa e abertura do simulado do AA5
import os,numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as nd
from pinta import *
C='gui__gs5__3_mg__33_combo__tex__'; B3='gui__gs5__3_mg__36_sce3event__tex__'; SB=W/'SCHLBKB.TTF'
def recorta(t,fonte,tam,traco=0):
    f=ImageFont.truetype(str(fonte),tam); b=f.getbbox(t,anchor='ls',stroke_width=traco); m=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8)); ImageDraw.Draw(m).text((4-b[0],4-b[1]),t,font=f,fill=255,anchor='ls',stroke_width=traco); return m,b[1]-4
def ransom(t,h,rng):
    """letras de tamanhos variados, recortadas, condensadas"""
    P_=[]; x=0
    for ch in t:
        if ch==' ': x+=int(h*.42); continue
        s=rng.choice([.86,.94,1,1.08,1.2]); tam=int(h*s*1.35); m,y=recorta(ch,rng.choice([SB,W/'ROCK.TTF',W/'georgiab.ttf',SB]),tam); w=int(m.width*.82); m=m.resize((w,m.height),Image.LANCZOS); P_.append((x,y+int(rng.uniform(-.08,.08)*h),m)); x+=w-2+int(h*.02)
    o=Image.new('L',(x+10,int(h*2.6))); b=int(h*1.7)
    for X,Y,m in P_: o.paste(255,(X,b+Y),m)
    return o.crop(o.getbbox())
def palavras(n,L):
    sz=1024; rng=np.random.RandomState(len(n)+sum(map(ord,L[0][0]))); al=np.zeros((sz,sz)); oa=abre(C+n+'_iml4.en'); o=np.zeros((sz,sz,4))
    for i,(a,b) in enumerate(L):
        c0=320*i
        for t,y0,y1 in((a,c0+14,c0+150),(b,c0+160,c0+306)):
            m=ransom(t,120,rng); k=min((y1-y0)/m.height,960/m.width); m=m.resize((int(m.width*k),int(m.height*k)),Image.LANCZOS); x=(sz-m.width)//2; y=(y0+y1-m.height)//2; al[y:y+m.height,x:x+m.width]=np.maximum(al[y:y+m.height,x:x+m.width],np.array(m)/255.)
    tex=nd.gaussian_filter(rng.rand(sz,sz),1.2); tex=(tex-tex.min())/np.ptp(tex); tinta=np.clip(28+60*(tex>.62)+25*tex,0,255)*np.ones((sz,sz))
    g=al>.5; D=nd.distance_transform_edt(~g); halo=np.clip((15-D)/4,0,1); brilho=np.exp(-D/13)*.9
    ruido=(rng.rand(sz,sz)<np.clip(np.exp(-D/34)*.75,0,1)*(nd.gaussian_filter(rng.rand(sz,sz),28)-.485)*28)*.75*np.exp(-D/60); ruido=nd.gaussian_filter(ruido,.6)*1.3
    A=np.clip(np.maximum(np.maximum(halo,brilho*.6),ruido),0,1); A[320*len(L)-2:]=0; o[...,:3]=255*(1-al[...,None])+tinta[...,None]*al[...,None]; o[...,3]=np.maximum(A,al)*255; salva(C+n+'_iml4.en',o)
def verdade(n,L):
    o=np.zeros((1024,1024,4)); o[...,:3]=255
    for i,t in enumerate(L):
        m,y=recorta(t,W/'timesbd.ttf',400,5); cap=-ImageFont.truetype(str(W/'timesbd.ttf'),400).getbbox('H',anchor='ls')[1]; k=(198 if not any(c in "ÁÉÍÓÚ" for x in L for c in x) else 172)/cap; w=min(int(m.width*k*.74),990); m=m.resize((w,int(m.height*k)),Image.LANCZOS); Y=int(236+254*i+y*k); r=np.array(m)/255.*255; y0=max(0,Y); y1=min(1024,Y+m.height); o[y0:y1,14:14+w,3]=np.maximum(o[y0:y1,14:14+w,3],r[y0-Y:y1-Y])
    salva(C+n+'_iml4.en',o)
def lousa():
    n='sce3_board00_iml4.en'; a=abre(B3+n); g=abre(B3+'sce3_board01_iml4.en'); o=np.zeros_like(a); o[...,:3]=255; ST=F/'fot-stickstd-b_apollo.otf'; tex=a[...,3]
    rng=np.random.RandomState(4); tx=.72+.28*np.clip((nd.gaussian_filter(rng.rand(2048,2048),(1,5))-.42)/.12,0,1)
    cel=[]
    for i,L in enumerate([['Limpar o','banheiro'],['Refazer','o exame','da Ordem'],['Corte de','30% no','salario'],['Demissao']]):
        z=np.zeros((1024,1024)); h=150; y=512-(len(L)-1)*125+55
        for j,t in enumerate(L):
            X=70 if i!=2 else 130; f=ImageFont.truetype(str(ST),200)
            if '30%' in t: # algarismos originais
                c=a[1024+60:1024+260,200:700,3]/255.; ys,xs=np.nonzero(c>.3); c=np.clip(c[ys.min():ys.max()+1,xs.min():xs.max()+1]*1.5,0,1); yy=int(y+j*250-c.shape[0]); z[yy:yy+c.shape[0],X:X+c.shape[1]]=c; X+=c.shape[1]+60; t=t[4:]
            m=Image.new('L',(1024,1024)); d=ImageDraw.Draw(m); d.text((X,y+j*250),t,font=f,fill=255,anchor='ls',stroke_width=2)
            if t=='salario': x=X+f.getlength('sal')+f.getlength('a')*.5; d.line([(x-5,y+j*250-128),(x+35,y+j*250-178)],fill=255,width=20)
            if t=='Demissao': x=X+f.getlength('Demiss')+f.getlength('a')*.5; b=y+j*250-140; d.line([(x-50,b+5),(x-18,b-22),(x+14,b+2),(x+48,b-25)],fill=255,width=18)
            z=np.maximum(z,np.array(m)/255.)
        print(i,np.flatnonzero(z.any(0))[[0,-1]]); cel.append(z); Y0,X0=i//2*1024,i%2*1024; o[Y0:Y0+1024,X0:X0+1024,3]=z*255*tx[Y0:Y0+1024,X0:X0+1024]
    salva(B3+n,o); q=g.copy()
    for k,(x,y) in enumerate([(1024,0),(0,1024),(1024,1024)]):
        old=a[k//2*1024:k//2*1024+1024,k%2*1024:k%2*1024+1024,3]>30; c=q[y:y+1024,x:x+1024]; al=np.repeat(c[...,3:],3,2); v=np.zeros((1024,1024,4)); v[...,:3]=al; m=nd.binary_dilation(old,iterations=5); s=preenche(v,m)[...,0]
        d=np.median((c[...,3]-s)[nd.binary_erosion(old,iterations=2)]); print('fantasma',d); c[...,3]=np.clip(s+cel[k]*max(12,min(d,40)),0,255)
    salva(B3+'sce3_board01_iml4.en',q)
def abertura():
    n='sce3_court_in_europe_iml4'; a=abre(B3+n); sh=a.shape; H=sh[0]
    for (y0,y1),t,cap,tr in(((.002,.1904),'Todos de Pé',.13,.012),((.1982,.3018),'Simulação da Simulação',.045,.004)):
        Y0,Y1=int(y0*H),int(y1*H); r=a[Y0:Y1,4:H-4]; ink=r[...,3]>0; cor=(26,26,26); orig=r.copy(); r[...]=0
        f=W/'framd.ttf'; m,y=recorta(t,f,400,int(400*tr)); c0=-ImageFont.truetype(str(f),400).getbbox('H',anchor='ls')[1]; k=min(cap*H/c0,.93*H/m.width); m=m.resize((int(m.width*k),int(m.height*k)),Image.LANCZOS); z=np.zeros(r.shape[:2]); yy=(z.shape[0]-m.height)//2; yy=max(6,yy); xx=(z.shape[1]-m.width)//2; h=min(m.height,z.shape[0]-yy); z[yy:yy+h,xx:xx+m.width]=np.array(m)[:h]/255.
        D=nd.distance_transform_edt(z<.5); halo=np.clip((10-D)/2,0,1); r[...,:3]=255*(1-z[...,None])+26*z[...,None]; r[...,3]=np.maximum(halo,z)*255; a[Y0:Y1,4:H-4]=r
    salva(B3+n,a)
palavras('sce1_keyword0',[('Uma pista','na máscara?'),('Cabelo branco','na máscara'),('O cabelo branco','é do L\'Beleza')])
palavras('sce2_keyword0',[('Marcas de dente','no walkie-talkie'),('2 mordidas','diferentes'),('2 canções','diferentes')])
palavras('sce3_keyword0',[('O corpo foi movido','durante a simulação'),('O corpo foi movido','durante o discurso'),('A estátua branca','também foi movida')])
palavras('sce4_keyword0',[('Havia uma terceira','pessoa no local'),('A pessoa','escondeu o rosto'),('A pessoa se passou','pela vítima')])
palavras('sce4_keyword1',[('A jaqueta','da vítima')])
verdade('sce1_truth',['O CABELO','BRANCO','É DO','L\'BELEZA']); verdade('sce2_truth',['EXISTEM','DUAS','ORCAS','DIFERENTES']); verdade('sce3_truth',['O CORPO FOI','ESCONDIDO','PELA ESTÁTUA','DO WRIGHT']); verdade('sce4_truth',['ATHENA','APUNHALOU','O VERDADEIRO','CULPADO'])
lousa(); abertura()
O=Image.new('RGB',(2000,1500),(90,90,120))
for i,x in enumerate([C+f'sce{k}_keyword0' for k in(1,2,3,4)]+[C+f'sce{k}_truth' for k in(1,2,3,4)]+[C+'sce4_keyword1',B3+'sce3_board00',B3+'sce3_board01',B3+'sce3_court_in_europe']):
    f=SAI/(x+'_iml4.en.png'); f=f if f.exists() else SAI/(x+'_iml4.png'); t=Image.open(f).convert('RGBA'); t.thumbnail((495,495)); O.paste(t,(i%4*500,i//4*500),t)
O.save(os.environ['S']+'/l5.png')
# sce4_keyword1 tem so 320 px de altura
_p=SAI/'gui__gs5__3_mg__33_combo__tex__sce4_keyword1_iml4.en.png'; _i=Image.open(_p); _i.crop((0,0,1024,320)).save(_p)
