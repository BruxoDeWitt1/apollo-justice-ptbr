# termos5.py regex [n] [gs4|gs5|gs6]: mostra original => traducao
import re,sys
from pathlib import Path
J=sys.argv[3] if len(sys.argv)>3 else 'gs5'; n=int(sys.argv[2]) if len(sys.argv)>2 else 6
def le(p): return dict(re.match(r'(\d+)=(.*)',l).groups() for l in p.read_text('utf-8').split('\n') if re.match(r'\d+=',l))
for p in sorted(Path('trabalho',J).rglob('*.txt')):
    q=Path('traducao',J)/p.relative_to(Path('trabalho',J))
    if not q.exists(): continue
    a,b=le(p),None
    for k,v in a.items():
        if re.search(sys.argv[1],re.sub(r'[/|^]',' ',v)):
            b=b or le(q); print(p.stem,k,v[:170],' => ',b.get(k,'?')[:170]); n-=1
            if n<=0: sys.exit()
