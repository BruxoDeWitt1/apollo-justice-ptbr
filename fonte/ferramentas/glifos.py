# Letras dos gritos originais (AA5/AA6, EN/FR/DE) como mascaras, separadas por componente conexo
import numpy as np
from pathlib import Path
from PIL import Image,ImageDraw
from scipy import ndimage as N
P=Path(__file__).resolve().parent.parent/'ref_gritos/png'
FONTE={'D':('gs5_bigfont01_iml4_de',(1900,1700,4096,4096)),'E':('gs5_bigfont01_iml4_en',(1900,1700,4096,4096)),
 'F':('gs5_bigfont00_iml4_fr',(0,0,3700,2560)),'G':('gs6_bigfont02_iml4_de',(0,0,1800,1100)),'N':('gs5_bigfont00_iml4_de',(0,0,2048,2560))}
def comps(k):
    f,b=FONTE[k]; a=np.array(Image.open(P/(f+'.png')).convert('RGBA').crop(b)).astype(int)
    m=(a[...,0]>104)&(a[...,3]>128); l,n=N.label(m); r=[]
    for i,s in enumerate(N.find_objects(l),1):
        c=(l[s]==i)
        if c.sum()>1500: r.append((s,c))
    return m.shape,r
if __name__=='__main__':
    import sys
    Y=0; O=Image.new('RGB',(1700,3600),'white'); d=ImageDraw.Draw(O)
    for k in FONTE:
        (h,w),r=comps(k); e=min(1.0,.42); im=Image.new('RGB',(w,h),'white')
        for i,(s,c) in enumerate(r):
            col=tuple(int(x) for x in np.random.RandomState(i+3).randint(40,200,3)); im.paste(col,(s[1].start,s[0].start),Image.fromarray((c*255).astype('uint8')))
        im=im.resize((int(w*e),int(h*e))); O.paste(im,(0,Y))
        for i,(s,c) in enumerate(r): d.text(((s[1].start+s[1].stop)/2*e,Y+(s[0].start+s[0].stop)/2*e),k+str(i),fill='black',font_size=26,stroke_width=2,stroke_fill='white')
        Y+=im.height+5
    O.crop((0,0,1700,Y)).save(sys.argv[1]+'/f.png'); print(Y)
