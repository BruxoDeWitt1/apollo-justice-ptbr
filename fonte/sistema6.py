# preenche @sceNN_system de um lote com o que já está em menus6.txt; mostra o que falta
import re,sys
menus={}
for l in open('trabalho/menus6.txt',encoding='utf-8'):
    if '=>' in l:
        a,b=l.rstrip('\n').split('=>',1)
        p=a.strip().split(' ',2)
        if len(p)==3: menus.setdefault(p[2].strip().lower(),b.strip())
lote,ep=sys.argv[1:3]
t=open(f'trabalho/lotes6/{lote}.txt',encoding='utf-8').read()
blk=re.search(rf'@{ep}_system[^\n]*\n(.*?)(?=\n@|\Z)',t,re.S)[1]
out=[f'@{ep}_system'];falta=[]
for l in blk.splitlines():
    m=re.match(r'(\d+)=(.*)',l)
    if m:
        k=m[2].strip().lower()
        if k in menus: out.append(f'{m[1]}={menus[k]}')
        else: falta.append(l)
open(f'trabalho/lotes6/tsys_{ep}.txt','w',encoding='utf-8').write('\n'.join(out)+'\n')
print(len(out)-1,'ok; faltam:');print('\n'.join(falta))
