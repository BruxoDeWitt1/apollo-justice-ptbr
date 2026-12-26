# traducao/imagens/nomes/*.png -> .tex do jogo em mod/, com releitura de conferencia
# uso: nomes_tex.py [i/n] [-exclui,...] ; so converte o que mudou
import sys,time,numpy as np
from pathlib import Path
B=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(B/'ferramentas/AJT-Tools'))
from AJTTools.plugins.tex.src import Tex
from PIL import Image
R=B/'ref_nomes/natives'; ok=0
L={p.relative_to(R/'stm').as_posix().replace('/','__').replace('.tex.719230324',''):p for p in [*R.rglob('*.en'),*R.rglob('*.719230324')]}
ex=[x for a in sys.argv[1:] if a[0]=='-' for x in a[1:].split(',')]; fila=[f for f in sorted((B/'traducao/imagens/nomes').glob('*.png')) if not any(x in f.name for x in ex)]
def saida(p): return B/'mod/natives'/p.relative_to(R)
pt=[a for a in sys.argv[1:] if '/' in a]; fila=fila[int(pt[0].split('/')[0])::int(pt[0].split('/')[1])] if pt else fila
fila=[f for f in fila if not saida(L[f.stem]).exists() or saida(L[f.stem]).stat().st_mtime<f.stat().st_mtime]
for f in fila:
    t0=time.time(); p=L[f.stem]; t=Tex(p); sz=t.image.size; t.import_file(f); assert t.image.size==sz
    o=B/'mod/natives'/p.relative_to(R); o.parent.mkdir(parents=True,exist_ok=True); t.save(o); v=Tex(o); a=np.array(v.image.convert('RGBA')).astype(int); b=np.array(Image.open(f).convert('RGBA')).astype(int); op=b[...,3]>250; ok+=1
    e=np.abs(a-b)[op].mean(); print(f.stem[-32:],sz,'mips',t.header.mipmap_count,'fmt',t.header.tex_format,p.stat().st_size,o.stat().st_size,'erro %.2f %s %.0fs'%(e,'OK' if p.stat().st_size==o.stat().st_size and e<4 else 'VERIFICAR',time.time()-t0))
print(ok)
