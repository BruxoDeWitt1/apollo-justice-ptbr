import re,sys
def ler(f):
    d={};a=None
    for l in open(f,encoding='utf-8'):
        l=l.rstrip('\n')
        if l.startswith('@'): a=l[1:]
        elif re.match(r'\d+=',l):
            k,v=l.split('=',1); d[(a,k)]=v
    return d
en={};pt={}
import os
for i in range(0,90):
    e=f'trabalho/lotes6/{i:03}.txt';p=f'trabalho/lotes6/t{i:03}.txt'
    if os.path.exists(p): en.update(ler(e)); pt.update(ler(p))
# uso: termos6.py menus | termos6.py busca regex [n]
if __name__!='__main__': pass
elif sys.argv[1]=='menus':
    for k,v in en.items():
        if k[0].startswith('m:') and len(v)<45 and k in pt: print(k[0][2:],k[1],v,'=>',pt[k])
else:
    n=int(sys.argv[3]) if len(sys.argv)>3 else 8
    for k,v in en.items():
        if re.search(sys.argv[2],v) and k in pt:
            print(v,'=>',pt[k]); n-=1
            if n==0: break
