# Compoe os baloes de grito em portugues com as letras originais do jogo
import sys,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
from scipy import ndimage as N
from glifos import comps,P
B=Path(__file__).resolve().parent.parent; OUT=B/'traducao/imagens/gui/gs4/06_effect'; OUT.mkdir(parents=True,exist_ok=True)
C={k:comps(k) for k in 'DEFGN'}
# P desenhado (o jogo nao tem P maiusculo; o F20 usado antes deixava um espinho no meio da perna)
PF=[(14,196),(40,160,62,128,88,98),(112,70,138,58,164,62),(200,68,216,98,213,134),(210,172,184,206,142,226),(150,262,152,300,144,340),(140,362,132,380,120,390),(94,384,66,366,48,346),(74,326,90,296,92,262),(93,236,86,210,70,190),(54,188,36,196,22,206)]
PM=[(90,166),(106,142,126,124,146,124),(162,128,162,152,150,170),(142,184,130,194,118,202),(110,190,100,176,90,166)]
def curva(c,k):
    o=[c[0]]
    for s in c[1:]:
        a=o[-1]; q=[a,s[:2],s[2:4],s[4:]]
        for t in np.linspace(0,1,40)[1:]: o.append(tuple(sum(w*v[i] for w,v in zip(((1-t)**3,3*t*(1-t)**2,3*t*t*(1-t),t**3),q)) for i in (0,1)))
    return [((x-10)*k,(y-56)*k) for x,y in o]
def pe(k=6):
    im=Image.new('L',(210*k,340*k)); d=ImageDraw.Draw(im); d.polygon(curva(PF,k),fill=255); d.polygon(curva(PM,k),fill=0)
    im=im.filter(ImageFilter.GaussianBlur(2.2*k)).point(lambda v:255 if v>127 else 0); return im.crop(im.getbbox())
def glifo(ids):
    if ids=='pe': return pe()
    if '^' in ids: # letra^acento: acento pequeno centrado acima da letra
        a,b=(glifo(x) for x in ids.split('^')); b=b.resize((int(b.width*.28*a.height/b.height),int(.28*a.height)),Image.LANCZOS)
        e=int(a.height*.24); o=Image.new('L',(max(a.width,int(a.width*.5)+b.width),a.height+e)); o.paste(a,(0,e)); o.paste(255,(int(a.width*.5),0),b); return o
    L=[C[i[0]][1][int(i[1:])] for i in ids.split('+')]
    y0=min(s[0].start for s,_ in L);x0=min(s[1].start for s,_ in L);y1=max(s[0].stop for s,_ in L);x1=max(s[1].stop for s,_ in L)
    m=np.zeros((y1-y0,x1-x0),bool)
    for s,c in L: m[s[0].start-y0:s[0].stop-y0,s[1].start-x0:s[1].stop-x0]|=c
    return Image.fromarray((m*255).astype('uint8'))
LET={'P':'pe','r':'D9','o':'E8','t':'E6','e':'E12','s':'D8','!':'E1+E5','E':'D0','p':'D6','T':'F3','a':'F30','g':'G0','u':'D11','i':'D2+D4','m':'N8','C':'E10','l':'N6','á':'F30^F1'}
def mascara(palavras,size,z=2):
    """palavra: (x inicial, [(letra, altura, base y, giro, alargamento)], folga px). Encosta cada letra na anterior."""
    R=[]
    # um 6o valor opcional na letra soma folga so para ela
    for x0,L,folga in palavras:
        ant=None; x=x0*z
        for ch,h,base,rot,k,*mais in L:
            g=glifo(LET[ch]); f=h*z/g.height; g=g.resize((int(g.width*h/g.height*k*z),int(h*z)),Image.LANCZOS); g=g.filter(ImageFilter.GaussianBlur(5)) if f>2.5 else g; g=g.rotate(rot,expand=True,resample=Image.BICUBIC)
            g=g.crop(g.getbbox()); a=np.array(g)>127; y=int(base*z)-a.shape[0]; p=np.zeros((size[1]*z,size[0]*z),bool)
            y=max(y,0); a=a[:p.shape[0]-y]
            if ant is not None:
                # menor x em que a folga minima entre as silhuetas e respeitada
                best=0
                for r in range(0,a.shape[0],4):
                    e=np.flatnonzero(a[r]); q=np.flatnonzero(ant[max(0,y+r-16):y+r+16].any(0))
                    if len(e) and len(q): best=max(best,q[-1]+(folga+sum(mais))*z-e[0])
                x=best
            x=int(max(0,x)); w=min(a.shape[1],p.shape[1]-x); p[y:y+a.shape[0],x:x+w]=a[:,:w]
            if w<a.shape[1]: print('passou da borda',ch,a.shape[1]-w)
            R.append(p); ant=p
    return R
def encaixa(R,W,H,z,x0=12,x1=1402):
    U=np.any(R,0); q=np.flatnonzero(U.any(0)); a,b=q[0],q[-1]+1; k=min(1,(x1-x0)*z/(b-a)); S=[]
    for m in R:
        g=Image.fromarray((m[:,a:b]*255).astype('uint8')).resize((int((b-a)*k),m.shape[0]),Image.LANCZOS)
        p=np.zeros((H*z,W*z),bool); p[:,x0*z:x0*z+g.width]=np.array(g)>127; S.append(p)
    print('largura x%.2f'%k); return S
def compoe(L,size,fundo,ext=(30,22),z=2):
    W,H=size; R=encaixa(mascara(L,(W+500,H),z),W,H,z)
    cv=Image.new('RGBA',(W*z,H*z)); f=fundo.resize((W*z,int(fundo.height*W*z/fundo.width)),Image.LANCZOS); cv.paste(f,(0,0))
    def dil(m,r): return N.distance_transform_edt(~m)<=r
    borda=3*z; somb=np.zeros((H*z,W*z),bool); n=int(max(ext)*z)
    U=np.zeros_like(somb)
    for m in R: U|=m
    U2=dil(U,borda)
    for t in range(0,n+1,2):
        dx=int(ext[0]*z*t/n);dy=int(ext[1]*z*t/n); somb[dy:,dx:]|=U2[:H*z-dy,:W*z-dx]
    def pinta(m,cor): cv.paste(cor,(0,0),Image.fromarray((m*255).astype('uint8')))
    pinta(somb,(126,8,12,255))
    for m in R: pinta(dil(m,borda),(126,8,12,255)); pinta(m,(250,0,0,255))
    return cv.resize(size,Image.BOX if z==2 else Image.LANCZOS)
LAY={
 'etc00a':((1472,1440),[(14,[('P',860,1030,0,.9),('r',400,800,4,.95),('o',390,760,0,.95),('t',470,730,0,.95),('e',370,680,0,.95),('s',350,645,0,1.05),('t',460,610,0,.95),('o',350,570,0,.95),('!',690,735,-10,.95)],-20)]),
 'etc00b':((1472,1440),[(14,[('C',800,850,0,1.1),('a',360,600,0,1.2),('l',460,545,0,1.1),('m',350,500,6,1.25,45),('a',330,410,0,1.2)],-12),(590,[('l',430,1040,0,1.2),('á',450,1010,0,1.3),('!',560,985,0,1.1)],-10)]),
 'etc012':((1472,1440),[(14,[('T',780,810,0,.95),('o',370,650,0,1.1),('m',380,600,6,1.1),('e',370,490,0,1.1)],-12),(420,[('e',400,1030,0,1.12),('s',380,980,0,1.2),('s',370,930,0,1.2),('a',390,890,0,1.1),('!',760,930,0,1.1)],-12)]),
 'minuku':((1472,1080),[(14,[('T',640,670,0,1),('e',360,500,0,1.15)],-12),(250,[('p',590,1030,0,1.08),('e',390,860,0,1.1),('g',500,940,0,.95),('u',340,710,0,1.1),('e',340,670,0,1.1),('i',430,620,0,1),('!',720,790,0,1.05)],-12)]),
}
if __name__=='__main__':
    b=Image.open(P/'gs5_bigfont01_iml4_de.png').convert('RGBA'); al=np.array(b)[...,3]>40; l,_=N.label(al); l=l==l[500,700]
    ss=N.find_objects(l.astype(int))[0]; a=np.array(b); a[~N.binary_dilation(l,iterations=2)]=0; b=Image.fromarray(a[ss]); S=sys.argv[1]; print(b.size)
    O=Image.new('RGB',(1500,1500),(90,90,120))
    for i,(n,(sz,W)) in enumerate(LAY.items()):
        if sys.argv[2:] and n not in sys.argv[2:]: continue
        f=Image.new('RGBA',sz); bb=b.resize((1415,1040),Image.LANCZOS); f.paste(bb,(8,14))
        im=compoe(W,sz,f); im.save(OUT/(n+'_iml4.png')); print(n,im.getbbox()); t=im.copy(); t.thumbnail((740,740)); O.paste(t,(i%2*750,i//2*750),t)
    O.save(S+'/g2.png')
