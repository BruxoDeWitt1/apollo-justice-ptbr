import sys
from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B/'AJT-Tools'))
from AJTTools.plugins.tex.src import Tex
from PIL import Image,ImageDraw
G=B.parent/'ref_gritos/natives/stm/gui'; I=B.parent/'ref_gritos/png'
def folha(L,out,w=500,h=420,c=3):
    im=Image.new('RGB',(w*c,h*-(-len(L)//c)),(90,90,120)); d=ImageDraw.Draw(im)
    for j,o in enumerate(L):
        t=Image.open(o).convert('RGBA'); t.thumbnail((w-6,h-20)); x,y=j%c*w,j//c*h; im.paste(t,(x,y),t); d.text((x+4,y+h-16),o.name,fill='white')
    im.save(out)
L={}
for p in sorted(G.rglob('*.tex.719230324*')):
    ln=p.suffix[1:] if p.suffix[1:] in('fr','de','en') else 'ja'
    o=I/(p.parts[len(G.parts)]+'_'+p.name.split('.')[0]+'_'+ln+'.png'); o.parent.mkdir(exist_ok=True); 
    if 'vsface' in o.name or 'vs0' in o.name: continue
    Tex(p).export_file(o); L[o.stem]=o
S=sys.argv[1]
folha([o for k,o in L.items() if k[:3]=='gs4' and 'etc002' not in k and 'etc014' not in k and k[-2:] in('fr','de')],S+'/a.png')
folha([o for k,o in L.items() if 'etc014' in k or 'etc002' in k],S+'/b.png')
folha([o for k,o in L.items() if k[:3]!='gs4'],S+'/c.png',w=400,h=420,c=4)
print(len(L))
