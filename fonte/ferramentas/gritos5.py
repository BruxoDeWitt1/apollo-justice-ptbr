# Gritos do AA5 (bigfont00/01 .en) em portugues, com as letras originais do jogo
import sys,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
import glifos,gritos
from glifos import P,comps
glifos.FONTE['S']=('gs5_bigfont01_iml4_en',(0,1792,1984,3328)); gritos.C['S']=comps('S')
L=gritos.LET
# S maiusculo = maior componente de "Silence"; acento circunflexo desenhado
L['S']='S%d'%max(range(len(gritos.C['S'][1])),key=lambda i:gritos.C['S'][1][i][1].sum())
L.update({'n':'F28','c':'E10','G':'G1','b':'E2','d':'F16'})
im=Image.new('1',(600,330)); ImageDraw.Draw(im).polygon([(0,300),(250,20),(350,0),(600,240),(520,330),(310,150),(90,330)],fill=1); m=np.array(im)
gritos.C['Z']=(m.shape,[((slice(0,330),slice(0,600)),m)]); L['ê']='E12^Z0'
OUT=glifos.P.parent.parent/'traducao/imagens/nomes'; OUT.mkdir(parents=True,exist_ok=True)
dil=lambda m,r:N.distance_transform_edt(~m)<=r
def estilo(R,W,H,z,y0=None,y1=None,ext=(38,42)):
    """R: mascaras (H*z,W*z) -> RGBA cinza do jogo"""
    U=np.any(R,0); ys=np.flatnonzero(U.any(1)); a=ys[0] if y0 is None else y0*z; b=ys[-1] if y1 is None else y1*z
    t=np.clip((np.arange(H*z)-a)/max(1,b-a),0,1); g=np.interp(t,[0,.15,.55,1],[140,160,232,238])[:,None]*np.ones((1,W*z))
    o=np.zeros((H*z,W*z,4)); o[...,:3]=66; d=dil(U,12*z); s=d.copy(); n=max(ext)*z
    for k in range(0,n+1,3):
        dx,dy=int(ext[0]*z*k/n),int(ext[1]*z*k/n); s[dy:,dx:]|=d[:H*z-dy,:W*z-dx]
    o[...,3]=s*255.
    for m in R:
        k=dil(m,8*z); o[k,:3]=66
        o[m,:3]=238; i=N.distance_transform_edt(m)>11*z; o[i,:3]=g[i][:,None]
    return Image.fromarray(o.astype('uint8')).resize((W,H),Image.BOX)
def cabe(R,W,H,z,cx):
    """escala/posiciona as mascaras na caixa cx=(x0,y0,x1,y1) descontando borda e sombra"""
    U=np.any(R,0); ys=np.flatnonzero(U.any(1)); xs=np.flatnonzero(U.any(0)); x0,y0,x1,y1=cx[0]+12,cx[1]+12,cx[2]-50,cx[3]-54
    w,h=xs[-1]+1-xs[0],ys[-1]+1-ys[0]; k=min((x1-x0)*z/w,(y1-y0)*z/h); nw,nh=int(w*k),int(h*k); X=int((x0+x1)/2*z-nw/2); Y=int((y0+y1)/2*z-nh/2); r=[]
    for m in R:
        g=Image.fromarray((m[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1]*255).astype('uint8')).resize((nw,nh),Image.LANCZOS); p=np.zeros((H*z,W*z),bool); p[Y:Y+nh,X:X+nw]=np.array(g)>127; r.append(p)
    print('escala %.2f'%k); return r
T=gritos.LAY; sem=lambda W:[(x,[c for c in l if c[0]!='!'],f+12) for x,l,f in W]
PAL={'calma':sem(T['etc00b'][1]),'tome':sem(T['etc012'][1]),'tepeguei':sem(T['minuku'][1]),'protesto':sem(T['etc00a'][1]),
  'entendi':[(14,[('E',860,1030,0,.95),('n',420,850,0,1),('t',560,800,0,1),('e',400,740,0,1.05),('n',400,700,0,1),('d',640,650,0,1),('i',470,600,0,1)],0)],

 'silencio':[(14,[('S',1000,1150,0,.95),('l',700,830,0,1),('ê',560,770,0,1),('n',390,735,0,1),('c',370,690,0,1),('i',470,700,0,1),('o',390,610,0,1)],4)]}
def palavra(n,W,H,cx,z=2): return estilo(cabe(gritos.mascara(PAL[n],(2600,1500),z),W,H,z,cx),W,H,z)
def letra(ch,W,H,cx,z=3,esc=1):
    g=gritos.glifo(L[ch]); m=np.array(g)>127; return estilo(cabe([m],W,H,z,cx),W,H,z,ext=(26,28))
if __name__=='__main__':
    S=sys.argv[1]; a=Image.open(P/'gs5_bigfont00_iml4_en.png').convert('RGBA'); b=Image.open(P/'gs5_bigfont01_iml4_en.png').convert('RGBA')
    for n,(x,y),cx in [('calma',(0,0),(120,30,1740,1300)),('entendi',(1872,0),(80,40,1700,1300)),('tome',(0,1328),(120,14,1740,1314)),('tepeguei',(1872,1328),(80,14,1720,1314)),('protesto',(0,2656),(60,20,1800,1300))]:
        a.paste(palavra(n,1872,1328,cx),(x,y))
    b.paste(palavra('silencio',1984,1536,(50,30,1960,1500)),(0,1792))
    ex=b.crop((3584,1792,3904,3072)) # "!" original
    C=[(1976,1792,2496,3072,'P',(19,200,505,1230)),(2496,1792,3072,3072,'r',(40,420,520,1080)),(3072,1792,3584,3072,'o',(20,330,480,1020)),
       (1984,3072,2304,3840,'t',(6,60,314,700)),(2304,3072,2624,3840,'e',(6,130,300,660)),(2624,3072,2944,3840,'s',(5,60,305,640)),(2944,3072,3200,3840,'t',(4,30,252,620)),(3200,3072,3520,3840,'o',(10,60,305,590))]
    for x0,y0,x1,y1,ch,cx in C: b.paste(letra(ch,x1-x0,y1-y0,cx),(x0,y0))
    q=Image.new('RGBA',(448,768)); e=ex.crop(ex.getbbox()); e=e.resize((int(e.width*.72),int(e.height*.72)),Image.LANCZOS); q.paste(e,(120,30)); b.paste(q,(3520,3072))
    o=Image.new('RGB',(1840,920),(90,90,120))
    for i,(t,n) in enumerate(((a,'00'),(b,'01'))):
        t.save(OUT/f'gui__gs5__1_ig__12_cutin__tex__bigfont{n}_iml4.en.png'); t=t.copy(); t.thumbnail((910,910)); o.paste(t,(i*920,0),t)
    o.save(S+'/b5.png')
