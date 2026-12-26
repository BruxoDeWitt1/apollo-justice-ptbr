import sys,re,csv,io
from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B/'AJT-Tools'))
from AJTTools.plugins.msg import MSGPlugin
from AJTTools.plugins.font.src.REFont import REFont
from fontTools.ttLib import TTFont
G=B.parent/'original/natives/stm'; T=B.parent/'textos/msg'
pl=MSGPlugin('csv','all'); tot=0; seen=False
for p in sorted(G.rglob('*.msg.22')):
    o=T/p.relative_to(G); 
    try: pl.export_file(p,o)
    except Exception as e: print('ERRO',p.name,repr(e)[:100]); continue
    c=Path(str(o)+'.csv'); r=list(csv.reader(io.open(c,encoding='utf-8-sig',newline='')))
    if not seen: print(r[0]); seen=True
    i=[k for k,x in enumerate(r[0]) if x.lower() in('english','en')][0]
    w=sum(len(re.findall(r"[A-Za-z0-9][\w'’.-]*",re.sub(r'<[^>]*>',' ',x[i]))) for x in r[1:] if len(x)>i); tot+=w
    ex=next((x[i] for x in r[1:] if len(x)>i and x[i].strip()),'')[:50]
    print(w,len(r)-1,p.relative_to(G).as_posix().replace('gamedesign/text/',''),repr(ex))
print('TOTAL',tot)
F=B.parent/'fontes'; F.mkdir(exist_ok=True); al='áàâãéêíóôõúüçÁÀÂÃÉÊÍÓÔÕÚÇºª'
for p in sorted(G.rglob('*.oft.1')):
    q=F/(p.name.split('.')[0]+'.otf'); REFont(p).export_file(q)
    try: cm=TTFont(q,fontNumber=0).getBestCmap(); print(p.name,'falta:',''.join(c for c in al if ord(c) not in cm) or 'nada')
    except Exception as e: print(p.name,repr(e)[:80])
