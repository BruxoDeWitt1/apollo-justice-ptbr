# texturas de todas as linguas (servem de fundo limpo para os letreiros): linguas.py PASTA_NATIVES -> ref_nomes/lang/NOME.LINGUA.png
import sys; from pathlib import Path
B=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(B/'ferramentas/AJT-Tools'))
from AJTTools.plugins.tex.src import Tex
from multiprocessing import Pool
O=B/'ref_nomes/lang'
def um(p):
    a,_,b=p.name.partition('.tex.719230324'); o=O/f"{a}{b or '.ja'}.png"
    if 'streaming' in str(p): return
    try: Tex(p).export_file(o)
    except Exception as e: return f'{p.name} {e!r}'[:100]
if __name__=='__main__':
    L=[p for p in Path(sys.argv[1]).rglob('*.tex.*')]
    with Pool(4) as p: print([r for r in p.map(um,L,1) if r][:5],len(L))
