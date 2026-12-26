# AA4: miniaturas de provas geradas a partir das artes grandes ja traduzidas (sift + cobre). Uso: thumbs4.py mini fonte [x0,y0,x1,y1 da fonte]
from cen4c import *
def faz(t,f,cx=None,base=None,**kw):
    o,n=en(f),ab(f); d=en(t) if base is None else base; H=sift(o,d,cx); r=cobre(d,o,n,H,box=cx,oc_=False,**kw); r[...,3]=d[...,3]; sal(t,r); return r
if __name__=='__main__':
    t,f=sys.argv[1:3]; print(t,f); faz(t,f,tuple(map(int,sys.argv[3].split(','))) if len(sys.argv)>3 else None)
