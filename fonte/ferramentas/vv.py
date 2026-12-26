# vv.py SAIDA LARG COLS [lang@|+]nome[:x0,y0,x1,y1] ... : recortes com regua (sem regua em +). LGD=pasta das linguas
import sys,os; from PIL import Image,ImageDraw; from pathlib import Path
B=Path(__file__).resolve().parent.parent; LD=B/'ref_nomes'/os.environ.get('LGD','lang5'); T=B/'traducao/imagens/nomes'
W,N=int(sys.argv[2]),int(sys.argv[3]); R=[]
for a in sys.argv[4:]:
    n,_,c=a.partition(':'); novo=n[0]=='+'; n=n.lstrip('+'); lg,_,m=n.rpartition('@'); lg=lg or 'en'
    f=sorted(LD.glob(m+'_iml*.'+lg+'.png')) or sorted(LD.glob(m+'_iml*.ja0.png')) or sorted((B/'ref_nomes/png').glob('*'+m+'_iml*.png'))
    if novo: f=sorted([p for p in T.glob('*__'+m+'_iml*.png') if os.environ.get('JOGO','gs5') in p.name])
    if not f: print('SEM',a); continue
    im=Image.open(f[0]).convert('RGBA'); c=[int(v) for v in c.split(',')] if c else [0,0,*im.size]; q=im.crop(c); k=W/q.width; q=q.resize((W,max(1,int(q.height*k))),Image.LANCZOS); bg=Image.new('RGB',q.size,(90,90,120)); bg.paste(q,(0,0),q); d=ImageDraw.Draw(bg)
    if not novo:
        st=next(s for s in(5,10,20,25,50,100,200,400,800) if s*k>=50)
        for v in range(-(-c[0]//st)*st,c[2],st): x=(v-c[0])*k; d.line([(x,0),(x,7)],fill=(255,0,255),width=2); d.text((x+2,0),str(v),fill=(255,0,0),font_size=11,stroke_width=1,stroke_fill='white')
        for v in range(-(-c[1]//st)*st,c[3],st): y=(v-c[1])*k; d.line([(0,y),(7,y)],fill=(0,160,255),width=2); d.text((8,y-6),str(v),fill=(0,0,255),font_size=11,stroke_width=1,stroke_fill='white')
    R.append(bg)
rows=[R[i:i+N] for i in range(0,len(R),N)]; O=Image.new('RGB',(W*N+4*N,sum(max(x.height for x in r)+4 for r in rows))); y=0
for r in rows:
    for i,x in enumerate(r): O.paste(x,(i*(W+4),y))
    y+=max(x.height for x in r)+4
O.save(sys.argv[1],quality=92); print(O.size)
