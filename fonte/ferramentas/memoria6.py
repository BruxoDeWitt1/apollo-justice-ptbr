"""AA6: aproveita do AA5 frases identicas (>14 letras; sistema: qualquer tamanho) e tira-as dos lotes6. Rodar uma vez, depois de lotes6.py faz."""
import re
from pathlib import Path
B=Path(__file__).resolve().parent.parent
le=lambda p:{int(m[1]):m[2] for m in re.finditer(r'^(\d+)=(.*)$',p.read_text('utf-8'),re.M)} if p.exists() else {}
M={}
for sub in('gs5','msg'):
    for p in sorted((B/'trabalho'/sub).glob('*.txt')):
        t=le(B/'traducao'/sub/p.name)
        for k,v in le(p).items():
            if k in t: M.setdefault((sub=='msg',v),t[k])
nome=re.compile(r"Fulbright|Woods|Blackquill's sister")
tot=0
for f in sorted((B/'trabalho/lotes6').glob('[0-9]*.txt')):
    out=[]; cur=None; add={}
    for l in f.read_text('utf-8').split('\n'):
        if l.startswith('@'): cur=l[1:]; out.append(l); continue
        m=re.match(r'(\d+)=(.*)',l)
        if m and cur:
            msg=cur.startswith('m:'); v=m[2]; pt=M.get((msg,v))
            if pt and (msg or len(v)>14 or 'system' in cur or not re.search('[A-Za-z]',v)): add.setdefault(cur,{})[int(m[1])]=pt; continue
        out.append(l)
    for c,d in add.items():
        msg=c.startswith('m:'); o=B/'traducao'/('msg' if msg else 'gs6')/(c.removeprefix('m:')+'.txt'); o.parent.mkdir(exist_ok=True); e=le(o); e={**d,**e}
        o.write_text('\n'.join(f'{k}={v}' for k,v in sorted(e.items())),'utf-8'); tot+=len(d)
    f.write_text('\n'.join(out),'utf-8')
print('aproveitadas',tot)
