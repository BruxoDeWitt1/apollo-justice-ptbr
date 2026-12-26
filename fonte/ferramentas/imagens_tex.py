# PNG traduzido -> .tex do jogo, com releitura de conferencia
import sys,time,numpy as np
from pathlib import Path
B=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(B/'ferramentas/AJT-Tools'))
from AJTTools.plugins.tex.src import Tex
from PIL import Image
R=B/'ref_gritos/natives/stm/gui/gs4/06_effect'; I=B/'traducao/imagens/gui/gs4/06_effect'; M=B/'mod/natives/stm/gui/gs4/06_effect'; M.mkdir(parents=True,exist_ok=True)
T=[('etc00a','.en','.en'),('etc00b','.en','.en'),('etc012','.en','.en'),('minuku','.en','.en'),('etc014','.fr','.en'),('etc002a','.fr','.en'),('etc002b','','')]
for n,mod,dest in T:
    t0=time.time(); f=R/f'{n}_iml4.tex.719230324{mod}'; t=Tex(f); sz=t.image.size; t.import_file(I/f'{n}_iml4.png'); assert t.image.size==sz,(n,sz,t.image.size)
    o=M/f'{n}_iml4.tex.719230324{dest}'; t.save(o); v=Tex(o); a=np.array(v.image.convert('RGBA')).astype(int); b=np.array(Image.open(I/f'{n}_iml4.png').convert('RGBA')).astype(int); op=b[...,3]>250
    print(n,sz,'mips',t.header.mipmap_count,'fmt',t.header.tex_format,'bytes',f.stat().st_size,o.stat().st_size,'erro medio %.2f alfa %.2f'%(np.abs(a-b)[op].mean(),np.abs(a-b)[...,3].mean()),'%.0fs'%(time.time()-t0))
