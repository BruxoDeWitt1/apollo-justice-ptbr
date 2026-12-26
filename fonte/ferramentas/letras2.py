import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage as N
P=Path(__file__).resolve().parent.parent/'ref_gritos/png'
SRC={'A':'a_iml4_fr','B':'b_iml4_fr','C':'a_iml4_en','X':'b_iml4_ja','Y':'a_iml4_de','Z':'b_iml4_de'}
def tinta(a,azul):
    # cobertura 0..1 da cor sobre o contorno branco
    a=a.astype(float); g=a[...,1]; return np.clip((255-g)/255,0,1)*(a[...,3]/255)
def comps(k,h=512):
    a=np.array(Image.open(P/f'gs4_etc002{SRC[k]}.png').convert('RGBA'))[:h]; t=tinta(a,0); l,n=N.label(t>.5); R=[]
    for i,s in enumerate(N.find_objects(l),1):
        m=l==i
        if m.sum()<300: continue
        y0,y1,x0,x1=s[0].start-3,s[0].stop+3,s[1].start-3,s[1].stop+3; y0=max(y0,0);x0=max(x0,0)
        R.append(((x0,y0),(t*N.binary_dilation(m,iterations=3))[y0:y1,x0:x1]))
    return R
if __name__=='__main__':
    import sys
    O=Image.new('L',(1472*2,512*3),255); d=ImageDraw.Draw(O)
    for j,k in enumerate(SRC):
        for i,((x,y),t) in enumerate(comps(k)):
            X,Y=j%2*1472+x,j//2*512+y; O.paste(150,(X,Y),Image.fromarray((t*255).astype('uint8'))); d.text((X+10,Y+t.shape[0]//2-20),k+str(i),fill=0,font_size=44)
    O.resize((1472,768)).save(sys.argv[1]+'/l.png')
