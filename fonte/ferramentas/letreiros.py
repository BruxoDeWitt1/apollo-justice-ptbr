# "Depoimento / da Testemunha" e "Interrogatorio / da Testemunha" com letras originais, no layout frances
import struct,sys,numpy as np
from pathlib import Path
from PIL import Image
from scipy import ndimage as N
from letras2 import P,SRC,tinta
B=Path(__file__).resolve().parent.parent; G=B/'ref_gritos/natives/stm/gui/gs4/06_effect'
OUT=B/'traducao/imagens/gui/gs4/06_effect'; MOD=B/'mod/natives/stm/gui/gs4/06_effect'
LIN=[('A',0,280,'Déposition'),('A',280,512,'dutémoin'),('B',0,226,'Contre-'),('B',226,512,'Interrogatoire'),('C',0,226,'Witness'),('C',226,512,'Testimony'),('X',226,512,'Examination'),('Z',0,226,'Kreuzverhör')]
LET={}
for k,y0,y1,txt in LIN:
    a=np.array(Image.open(P/f'gs4_etc002{SRC[k]}.png').convert('RGBA'))[y0:y1]; t=tinta(a,0); l,n=N.label(t>.5); C=[]
    for i,s in enumerate(N.find_objects(l),1):
        m=l==i
        if m.sum()>300: C.append((s,m))
    alt=[c for c in C if c[0][0].stop-c[0][0].start>(70 if '-' not in txt else 20)]; ac=[c for c in C if c not in alt and c[0][0].stop-c[0][0].start>=20]
    alt.sort(key=lambda c:c[0][1].start+c[0][1].stop); assert len(alt)==len(txt),(txt,len(alt))
    ref=[c for c,h in zip(alt,txt) if h in 'ntDIWTEK' ]; base=int(np.median([c[0][0].stop for c in ref]))
    for c,h in zip(alt,txt):
        m=c[1].copy()
        if h in 'iéö':
            cx=(c[0][1].start+c[0][1].stop)/2
            for q in ac:
                if abs((q[0][1].start+q[0][1].stop)/2-cx-18)<45: m|=q[1]; AC=q if h=='é' else None
            if h=='é': LET['´']=(t*N.binary_dilation(AC[1],iterations=3),base,AC[0],c[0])
        e=t*N.binary_dilation(m,iterations=3); ys,xs=np.nonzero(e>.02); LET.setdefault(h,(e[ys.min():ys.max()+1,xs.min():xs.max()+1],ys.min()-base))
        if h=='é': m2=t*N.binary_dilation(c[1],iterations=3); ys,xs=np.nonzero(m2>.02); LET.setdefault('e',(m2[ys.min():ys.max()+1,xs.min():xs.max()+1],ys.min()-base))
# ó = o + acento do é
(e,b,qa,qe)=LET.pop('´'); o,oy=LET['o']; ac=e[qa[0].start-4:qa[0].stop+4,qa[1].start-4:qa[1].stop+4]; dx=(qa[1].start-qe[1].start)-4+3; dy=qa[0].start-4-b-oy
c=np.zeros((o.shape[0]-dy,max(o.shape[1],dx+4+ac.shape[1]))); c[-dy:,:o.shape[1]]=o; c[:ac.shape[0],dx+4:dx+4+ac.shape[1]]=np.maximum(c[:ac.shape[0],dx+4:dx+4+ac.shape[1]],ac); LET['ó']=(c,oy+dy)
from PIL import ImageFont,ImageDraw
F=ImageFont.truetype('C:/Windows/Fonts/calibriz.ttf',1000)
def glifo(ch,alt,ref,larg=1.0,eng=0):
    # ch na escala em que 'ref' tem altura alt; devolve mascara e y relativo a linha de base
    b=F.getbbox(ref,anchor='ls'); k=alt/(b[3]-b[1]); q=F.getbbox(ch,anchor='ls'); im=Image.new('L',(q[2]-q[0]+80,q[3]-q[1]+80)); ImageDraw.Draw(im).text((40-q[0],40-q[1]),ch,font=F,fill=255,anchor='ls',stroke_width=eng)
    g=np.array(im.resize((round(im.width*k*larg),round(im.height*k)),Image.LANCZOS))/255.; return g,round((q[1]-40)*k)
ox=LET['o'][0].shape[0]-6; CAP=LET['D'][0].shape[0]-6
LET['A']=glifo('A',CAP,'D',1.0,9); LET['c']=glifo('c',ox,'o',1.0,9); LET['ç']=glifo('ç',ox,'o',1.0,9)
t,ty=glifo('ã',ox,'o',1.0,9); a0=glifo('a',ox,'o',1.0,9)[1]; til=t[:a0-ty-4 if a0-ty>10 else 40]; xs=np.flatnonzero((til>.3).any(0)); til=til[:,xs[0]-3:xs[-1]+4]
g,y=LET['a']; dx=(g.shape[1]-til.shape[1])//2+16; W=max(g.shape[1],dx+til.shape[1]); y0=ty; c=np.zeros((y+g.shape[0]-y0,W)); c[y-y0:,:g.shape[1]]=g; c[:til.shape[0],dx:dx+til.shape[1]]=np.maximum(c[:til.shape[0],dx:dx+til.shape[1]],til); LET['ã']=(c,y0)
print(''.join(sorted(LET)))
def palavra(txt,folga=9,esp=78):
    W=np.zeros((400,1600)); base=250; ant=None; x=40
    for h in txt:
        if h==' ': fol=folga+esp; continue
        g,y=LET[h]; a=g>.5; best=x
        if ant is not None:
            best=0; f=fol if 'fol' in dir() else folga
            for r in range(a.shape[0]):
                e=np.flatnonzero(a[r]); R=base+y+r; q=np.flatnonzero(ant[max(0,R-5):R+6].any(0))
                if len(e) and len(q): best=max(best,q[-1]+f-e[0])
        fol=folga
        ant=np.zeros(W.shape,bool); ant[base+y:base+y+g.shape[0],best:best+g.shape[1]]=a; W[base+y:base+y+g.shape[0],best:best+g.shape[1]]=np.maximum(W[base+y:base+y+g.shape[0],best:best+g.shape[1]],g)
    xs=np.flatnonzero(W.any(0)); return W[:,xs[0]:xs[-1]+1],base
def rects(n):
    u=bytearray((G/n).read_bytes()); k,=struct.unpack('<I',u[12:16]); o,=struct.unpack('<I',u[40:44]); return u,o,[[a*b for a,b in zip(struct.unpack('<4f',u[o+8+32*i:o+32*i+24]),(1472,1440)*2)] for i in range(k)]
BORDA=21
def faz(letra,cor,linhas,saida):
    orig=np.array(Image.open(P/f'gs4_etc002{letra}_iml4_fr.png').convert('RGBA')); u,o,R=rects(f'uv_etc002{letra}_2line.uvs.8.fr'); n1=len(R)-9
    t0=tinta(orig,0); al=orig[...,3]/255.
    novo=np.zeros((1440,1472)); ink=novo.copy(); LR=[(2,276),(282,504)]; bl=[(196,),(0,)]
    for j,(txt,yb) in enumerate(linhas):
        w,b=palavra(txt); k=min(1,1060/w.shape[1]); print(txt,w.shape[1],'x%.2f'%k)
        if k<1: w=np.array(Image.fromarray((w*255).astype('uint8')).resize((int(w.shape[1]*k),400),Image.LANCZOS))/255.
        x=round(729-w.shape[1]/2); y=LR[j][0]+yb-b; y0=max(0,-y); ink[y+y0:y+400,x:x+w.shape[1]]=np.maximum(ink[y+y0:y+400,x:x+w.shape[1]],w[y0:])
    for a,b in LR:  # contorno branco por linha
        m=np.zeros_like(ink); m[a-2:b+2]=ink[a-2:b+2]; dd=N.distance_transform_edt(m<.5); c=np.clip(BORDA+.5-dd,0,1); c=np.maximum(c,N.binary_fill_holes(c>.5)); c[:a]=0; c[b:]=0; novo=np.maximum(novo,c)
    tf=ink.copy(); ag=novo.copy()
    for s,ini in((0,0),(n1,1)):
        oy0=R[s+1 if s else 0][1]; ny0=LR[ini][0]
        for i in range(2,9):
            x0,y0,x1,y1=R[s+i]; X0,Y0,X1,Y1=round(x0),round(y0),min(round(x1),1472),round(y1); fr=t0[Y0:Y1,X0:X1]; fa=al[Y0:Y1,X0:X1]; H,W=fr.shape; oy=round(oy0)
            best=min(((np.abs(al[oy:oy+H,dx:dx+W-34]-fa[:,:W-34]).mean(),dx) for dx in range(0,1472-W+34))) ; dx=best[1]
            bt=np.pad(t0,((0,0),(0,60)))[oy:oy+H,dx:dx+W]; ok=(bt>.95)&(fa>.9); lum=np.where(ok,1-fr,0); sg=9
            wm=N.gaussian_filter(lum,sg)/np.maximum(N.gaussian_filter(ok.astype(float),sg),1e-4); far=N.distance_transform_edt(~ok)>40; wm[far]=0
            cn=np.pad(ink,((0,0),(0,60)))[ny0:ny0+H,dx:dx+W]; an=np.pad(novo,((0,0),(0,60)))[ny0:ny0+H,dx:dx+W]
            tf[Y0:Y1,X0:X1]=cn*(1-np.clip(wm,0,1)); ag[Y0:Y1,X0:X1]=an; print(i,dx,round(best[0],4),end=' | ')
    print()
    im=np.zeros((1440,1472,4)); c=np.array(cor,float); im[...,:3]=255*(1-tf[...,None])+c*tf[...,None]; im[...,3]=ag*255; r=Image.fromarray(im.round().astype('uint8')); r.save(OUT/saida)
    if letra=='b':
        for s in(0,n1):
            for i,(a,b) in enumerate(LR): struct.pack_into('<4f',u,o+8+32*(s+i),R[s+i][0]/1472,a/1440,R[s+i][2]/1472,b/1440)
        struct.pack_into('<4f',u,o+8+32*9,1440/1472,1425/1440,1470/1472,1438/1440)
    (MOD/f'uv_etc002{letra}_2line.uvs.8').write_bytes(u); return r
ra=faz('a',(48,0,249),[('Depoimento',196),('da Testemunha',196)],'etc002a_iml4.png')
rb=faz('b',(251,2,18),[('Acareação',196),('da Testemunha',196)],'etc002b_iml4.png')
d=bytearray((G/'etc002.gui.620035.fr').read_bytes())
for p,v,n in((16128,44581,44573),(17272,44597,44581)): assert struct.unpack('<Q',d[p:p+8])[0]==v; struct.pack_into('<Q',d,p,n)
(MOD/'etc002.gui.620035.en').write_bytes(d)
if __name__=='__main__':
    print([tuple(np.array(Image.open(P/f'gs4_etc002{x}.png').convert('RGB')).reshape(-1,3)[(tinta(np.array(Image.open(P/f'gs4_etc002{x}.png').convert('RGBA')),0)>.99).ravel()][0]) for x in('a_iml4_fr','b_iml4_fr')])
    O=Image.new('RGB',(2944,1440),(90,90,120)); O.paste(ra,(0,0),ra); O.paste(rb,(1472,0),rb); O.resize((1472,720)).save(sys.argv[1]+'/q.png')
