"""lotes5.py faz : junta trabalho/gs5 (e msg gs5) em trabalho/lotes5/NNN.txt  |  lotes5.py aplica ARQ... : separa lote traduzido (cabecalhos @arquivo) em traducao/"""
import sys,re
from pathlib import Path
B=Path(__file__).resolve().parent.parent; L=B/'trabalho/lotes5'; L.mkdir(exist_ok=True); sys.stdout.reconfigure(encoding='utf-8')
if sys.argv[1]=='faz':
    TAM=27000; vis=set()
    ms=[p for p in sorted((B/'trabalho/msg').glob('*gs5*.txt'))]; sc=sorted((B/'trabalho/gs5').glob('*.txt'),key=lambda p:(0 if p.name=='sce00_system.txt' else 1 if p.name[:3]=='sce' else 2 if p.name[:5]=='macro' else 3,p.name))
    blocos=[]
    for p in ms+sc:
        o=[]
        for l in p.read_text('utf-8').split('\n'):
            m=re.match(r'\d+=(.*)',l)
            if m and p in ms:
                if m[1] in vis or not re.search('[A-Za-z]',m[1]) or '未使用' in m[1]: continue
                vis.add(m[1])
            o.append(l)
        if any(x and x[0]!='#' for x in o): blocos.append(('m:' if p in ms else '')+p.stem+'\n'+'\n'.join(o))
    n=0;cur='@'+blocos[0]
    res=[]
    for b in blocos[1:]:
        if len(cur)+len(b)>TAM or (b.startswith('sce00_system')): res.append(cur);cur='@'+b
        else: cur+='\n@'+b
    res.append(cur)
    for i,c in enumerate(res): (L/f'{i:03}.txt').write_text(c,'utf-8'); print(i,len(c),re.findall('@(\S+)',c)[0],end=' ; ')
else:
    for f in sys.argv[2:]:
        for b in re.split(r'^@',Path(f).read_text('utf-8'),flags=re.M)[1:]:
            h,_,c=b.partition('\n'); h=h.strip(); m=h.startswith('m:'); h=h.removeprefix('m:')
            orig=B/('trabalho/msg' if m else 'trabalho/gs5')/(h+'.txt'); assert orig.exists(),h
            o=B/('traducao/msg' if m else 'traducao/gs5')/(h+'.txt'); d={}
            for t in ((o.read_text('utf-8') if o.exists() else ''),c):
                for l in t.split('\n'):
                    k=re.match(r'(\d+)=(.*)',l)
                    if k: d[int(k[1])]=k[2].rstrip()
                    elif l.strip() and l[0]!='#': print('LINHA SOLTA',h,l[:80])
            o.write_text('\n'.join(f'{k}={v}' for k,v in sorted(d.items())),'utf-8')
