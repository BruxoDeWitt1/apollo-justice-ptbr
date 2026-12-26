# ver.py SAIDA largura_col ncols nome... : folha com grade de coordenadas (px reais) ; nome[:x0,y0,x1,y1]
import sys,os
from PIL import Image,ImageDraw
from pathlib import Path
B=Path(__file__).resolve().parent.parent; P=B/'ref_nomes/png'; T=B/'traducao/imagens/nomes'
def acha(n): 
    novo=n.startswith('+'); n=n.lstrip('+'); L=[p for p in P.glob('*'+n+'_iml?.en.png')] or [p for p in P.glob('*'+n+'_iml?.png')]; p=sorted(L,key=lambda p:(os.environ.get('JOGO','gs5') not in p.name,len(p.name)))[0]; return T/p.name if novo else p
if __name__=='__main__':
    S,W,N=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); R=[]
    for a in sys.argv[4:]:
        n,_,c=a.partition(':'); im=Image.open(acha(n)).convert('RGBA'); c=[int(v) for v in c.split(',')] if c else [0,0,*im.size]; q=im.crop(c); k=W/q.width; q=q.resize((W,int(q.height*k)),Image.LANCZOS); bg=Image.new('RGB',q.size,(90,90,120)); bg.paste(q,(0,0),q); d=ImageDraw.Draw(bg)
        st=next(s for s in(5,10,20,25,50,100,200,400) if s*k>=45)
        if not n.startswith('+'):
            for v in range(-(-c[0]//st)*st,c[2],st): x=(v-c[0])*k; d.line([(x,0),(x,bg.height)],fill=(255,0,255),width=1); d.text((x+1,0),str(v),fill=(255,0,0),font_size=11)
            for v in range(-(-c[1]//st)*st,c[3],st): y=(v-c[1])*k; d.line([(0,y),(W,y)],fill=(0,160,255),width=1); d.text((0,y+1),str(v),fill=(0,0,255),font_size=11)
        d.text((4,bg.height-16),f'{n} {im.size}',fill='red',font_size=13); R.append(bg)
    rows=[R[i:i+N] for i in range(0,len(R),N)]; O=Image.new('RGB',(W*N,sum(max(x.height for x in r)+4 for r in rows))); y=0
    for r in rows:
        for i,x in enumerate(r): O.paste(x,(i*W,y))
        y+=max(x.height for x in r)+4
    O.save(S); print(O.size)
