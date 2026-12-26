# "Inocente" / "Culpado": usa o layout frances (Non coupable / Coupable) com letras, recortes e posicoes novos
import struct,sys,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
B=Path(__file__).resolve().parent.parent; G=B/'ref_gritos/natives/stm/gui/gs4/06_effect'
OUT=B/'traducao/imagens/gui/gs4/06_effect'; MOD=B/'mod/natives/stm/gui/gs4/06_effect'; MOD.mkdir(parents=True,exist_ok=True); OUT.mkdir(parents=True,exist_ok=True)
F=B/'fontes/fot-telopminpron-h.otf'
ref=np.array(Image.open(B/'ref_gritos/png/gs4_etc014_iml4_fr.png').convert('RGBA'))
n=(ref[:512,:252,0]>128)&(ref[:512,:252,3]>128); ys=np.flatnonzero(n.any(1)); xs=np.flatnonzero(n.any(0)); H0,BASE,W0=ys[-1]-ys[0]+1,ys[-1]+1,xs[-1]-xs[0]+1
f=ImageFont.truetype(str(F),1000); b=f.getbbox('N',anchor='ls'); sy=H0/(b[3]-b[1]); sx=W0/(b[2]-b[0]); print('N',H0,W0,'base',BASE,'escala',sy,sx)
Z=4; PAD=16; STR=11
def letra(ch,preta):
    """celula 512 de altura; devolve imagem, origem x do avanco dentro da celula"""
    b=f.getbbox(ch,anchor='ls'); g=Image.new('L',(b[2]-b[0]+20,1400)); ImageDraw.Draw(g).text((10-b[0],1000),ch,font=f,fill=255,anchor='ls')
    g=g.resize((round(g.width*sx*Z),round(1400*sy*Z)),Image.LANCZOS); W=round((b[2]-b[0])*sx)+2*PAD; W+=W%2
    m=Image.new('L',(W*Z,512*Z)); m.paste(g,(round((PAD-10*sx)*Z),round((BASE-(5 if preta else 0)-1000*sy)*Z)))
    from scipy import ndimage as N
    a=np.array(m)>127; o=N.distance_transform_edt(~a)<=STR*Z
    cor,cont=((0,0,0),(255,255,255)) if preta else ((255,255,255),(0,0,0))
    im=np.zeros((512*Z,W*Z,4),'uint8'); im[o]=cont+(255,); im[a]=cor+(255,)
    r=Image.fromarray(im).resize((W,512),Image.BOX); q=np.array(r); q[q[...,3]==0]=cont+(0,); return Image.fromarray(q),b[0]*sx-PAD
K=157/170
def pos(txt,centro,folga=0):
    x=0;P=[];ext=[]
    for ch in txt:
        im,o=letra(ch,False); P.append((x+o+im.width/2)*K); ext+=[(x+o+PAD)*K,(x+o+im.width-PAD)*K]; x+=f.getlength(ch)*sx+folga
    d=centro-(min(ext)+max(ext))/2; return [p+d for p in P],min(ext)+d,max(ext)+d
atlas=Image.new('RGBA',(2048,1024)); rects=[]; VAZIO=(2000/2048,900/1024,2040/2048,1000/1024)
def linha(txt,slots,y,preta):
    x=0; R=[VAZIO]*slots; larg=[None]*slots
    for i,ch in enumerate(txt):
        im,_=letra(ch,preta); atlas.paste(im,(x,y)); R[i]=(x/2048,y/1024,(x+im.width)/2048,(y+512)/1024); larg[i]=im.width; x+=im.width
    assert x<=1990,x; return R,larg
r1,l1=linha('Inocente',11,0,False); r2,l2=linha('Culpado',8,512,True); atlas.save(OUT/'etc014_iml4.png')
u=bytearray((G/'uv_etc014.uvs.8.fr').read_bytes()); k=struct.unpack('<I',u[12:16])[0]; o=struct.unpack('<I',u[40:44])[0]; old=[struct.unpack('<4f',u[o+8+32*i:o+32*i+24]) for i in range(k)]; assert k==19,k
for i,r in enumerate(r1+r2): struct.pack_into('<4f',u,o+8+32*i,*r)
(MOD/'uv_etc014.uvs.8.en').write_bytes(u)
d=bytearray((G/'etc014.gui.620035.fr').read_bytes())
p1,a1,b1=pos('Inocente',960,6); p2,a2,b2=pos('Culpado',960,10); print('na tela',round(a1),round(b1),round(a2),round(b2))
NG=[55289,55325,55337,55313,55349,55361,55373,55385,55397,55481,55493]; GU=[55409,55421,55433,55445,55457,55469,55505,55517]
VN=[245,420,570,785,918,1064,1215,1364,1502,1622,1728]; VG=[496,660,807,958,1106,1244,1365,1471]
for A,V,P in((NG,VN,p1),(GU,VG,p2)):
    for a,v in zip(A,V): assert struct.unpack('<2f',d[a:a+8])==(v,608),(a,v)
    for a,p in zip(A,P): struct.pack_into('<f',d,a,round(p))
BN=[42112,42304,42496]+[42720+288*i for i in range(8)]; BG=[50168]+[50360+256*i for i in range(7)]
for Bl,fim,lar,ini in((BN,44930,l1,0),(BG,52090,l2,11)):
    for j,(a,z) in enumerate(zip(Bl,Bl[1:]+[fim])):
        if j>=len(lar) or lar[j] is None: continue
        velho=(old[ini+j][2]-old[ini+j][0])*2048; c=0
        for i in range(a,z,32):
            v=struct.unpack('<d',d[i:i+8])[0]
            if 100<v<400: struct.pack_into('<d',d,i,v*lar[j]/velho); c+=1; u_=v*lar[j]/velho
        assert abs(u_/lar[j]-.925)<.02,(j,u_,lar[j],c)
(MOD/'etc014.gui.620035.en').write_bytes(d)
if __name__=='__main__':
    O=Image.new('RGB',(1920,1300),(120,90,90))
    for q,(R,P,L,y) in enumerate(((r1,p1,l1,300),(r2,p2,l2,900))):
        for r,p,l in zip(R,P,L):
            c=atlas.crop((round(r[0]*2048),round(r[1]*1024),round(r[2]*2048),round(r[3]*1024))).resize((round(l*.925),474)); O.paste(c,(round(p-c.width/2),y-237),c)
    O.save(sys.argv[1]+'/p.png')
