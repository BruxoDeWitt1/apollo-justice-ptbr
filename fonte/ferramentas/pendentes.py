import re
from pathlib import Path
B=Path(__file__).resolve().parent.parent; f=0
for p in sorted((B/'trabalho/gs4').glob('*.txt')):
    if p.stem in('action_studio','art_library'): continue
    n=set(re.findall(r'^(\d+)=',p.read_text('utf-8'),re.M)); q=B/'traducao/gs4'/p.name; t=set(re.findall(r'^(\d+)=',q.read_text('utf-8'),re.M)) if q.exists() else set()
    if n-t: print(p.stem,'faltam',len(n-t),'de',len(n)); f+=len(n-t)
print('total pendente',f)
