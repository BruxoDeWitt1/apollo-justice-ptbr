import sys,re,collections
from pathlib import Path
B=Path('.').resolve(); sys.path.insert(0,'AJT-Tools')
from AJTTools.plugins.script.src import AA4Script
from PIL import ImageFont
fs={n:ImageFont.truetype(f'../fontes/{n}.otf',40) for n in('fot-rodincattleyapro-b','fot-seuratpron-m','linotypesyntaxlttrpro-md','fot-udkakugo_smallpr6-m')}
for lg,root in(('en','original'),('fr','ref_fr_de'),('de','ref_fr_de')):
    L=[];n3=collections.Counter()
    for p in (B.parent/root/'natives/stm/gamedesign/gs4/scriptbinary').glob('sc*.'+lg):
        for e in AA4Script(p).entries:
            for pg in re.split(r'<(?:PAGE|NEXT|NEXT_AUTO|_END_)>',e.data.replace('\n','')):
                ls=[re.sub(r'<[^>]*>','',x) for x in pg.split('<b>')]; n3[len(ls)]+=1; L+=ls
    print(lg,'linhas/pag',sorted(n3.items()))
    L=[x for x in L if x]
    print(' chars',sorted(collections.Counter(map(len,L)).items())[-12:])
    for n,f in fs.items():
        w=sorted(((f.getlength(x),x) for x in L),reverse=True); print(' ',n,[(round(a),b) for a,b in w[:4]], round(w[len(w)//200][0]))
