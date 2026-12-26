# compara os ids pedidos em cada lote (NNN.txt) com os traduzidos (todos os t*.txt)
import re,glob,os
D='trabalho/lotes6/'
def le(f):
    r={};a=None
    for l in open(f,encoding='utf-8'):
        if l.startswith('@'): a=l.strip()
        else:
            m=re.match(r'(\d+)=',l)
            if m and a: r[(a,int(m.group(1)))]=1
    return r
src={}
for f in sorted(glob.glob(D+'[0-9][0-9][0-9].txt')):
    n=os.path.basename(f)[:3]
    for k in le(f): src[k]=n
fim=max(int(os.path.basename(f)[1:4]) for f in glob.glob(D+'t[0-9][0-9][0-9].txt'))
tr={}
for f in glob.glob(D+'t*.txt'):
    for k in le(f): tr[k]=os.path.basename(f)
arqs={k[0] for k in src}
for k in sorted(src):
    if int(src[k])<=fim and k not in tr: print('FALTA',k,src[k])
for k in sorted(tr):
    if k not in src and k[0] in arqs: print('SOBRA',k,tr[k])
