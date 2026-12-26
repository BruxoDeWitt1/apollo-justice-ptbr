# folhao.py SAIDA_PREFIXO regex [regex_exclui] : folhas numeradas 5x5 das imagens ainda sem versao traduzida
import sys,re,hashlib
from pathlib import Path
from PIL import Image,ImageDraw
B=Path(__file__).resolve().parent.parent; T={p.name for p in (B/'traducao/imagens/nomes').glob('*.png')}; vis=set(); L=[]
for p in sorted((B/'ref_nomes/png').glob('*.png')):
    if p.name in T or not re.search(sys.argv[2],p.name) or (len(sys.argv)>3 and re.search(sys.argv[3],p.name)): continue
    h=hashlib.md5(p.read_bytes()).hexdigest()
    if h in vis: continue
    vis.add(h); im=Image.open(p)
    if min(im.size)<48: continue
    L.append(p)
W=390; N=25
for k in range(0,len(L),N):
    O=Image.new('RGB',(5*W,5*W),(80,80,105)); d=ImageDraw.Draw(O)
    for j,p in enumerate(L[k:k+N]):
        im=Image.open(p).convert('RGBA'); im.thumbnail((W-4,W-18),Image.LANCZOS); x,y=j%5*W,j//5*W; O.paste(im,(x,y+14),im); d.text((x,y),f'{k+j} '+re.sub(r'_iml.*','',p.name)[-54:],fill=(255,255,0),font_size=13)
    O.save(f'{sys.argv[1]}{k//N:02}.jpg',quality=90)
Path(sys.argv[1]+'.txt').write_text('\n'.join(f'{i}\t{p.name}\t{Image.open(p).size}' for i,p in enumerate(L)),'utf-8'); print(len(L),'imagens',-(-len(L)//N),'folhas')
