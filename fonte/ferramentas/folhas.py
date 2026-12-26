# folhas.py SAIDA LARG COLS nome:x0,y0,x1,y1 -> recorte em todas as linguas
import sys; from fundo6 import *
S,w,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); n,_,c=sys.argv[4].partition(':'); ls,A=pilha([p for p in LG.glob('*'+n+'*.png')][0].name.split('.')[0]); c=[int(v) for v in c.split(',')] if c else [0,0,A.shape[2],A.shape[1]]; print(ls,A.shape)
im=[Image.fromarray(a.astype('uint8')).convert('RGB').crop(c) for a in A]; h=int(w*(c[3]-c[1])/(c[2]-c[0])); O=Image.new('RGB',(w*cols,h*-(-len(im)//cols)))
for i,x in enumerate(im): O.paste(x.resize((w,h),Image.LANCZOS),(i%cols*w,i//cols*h))
O.save(S)
