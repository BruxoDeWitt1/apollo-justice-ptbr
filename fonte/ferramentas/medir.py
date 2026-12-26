import sys,re,collections,tempfile,io,csv,traceback
from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B/'AJT-Tools'))
from AJTTools.plugins.script.src import AA4Script,AA56Script
from AJTTools import REPak
from AJTTools.plugins.msg import MSGPlugin
from AJTTools.plugins.font.src.REFont import REFont
from fontTools.ttLib import TTFont
G=B.parent/'original/natives/stm'; T=B.parent/'textos'; tmp=Path(tempfile.mkdtemp())
pal=lambda s:len(re.findall(r"[A-Za-z0-9][\w'’.-]*",re.sub(r'<[^>]*>',' ',s)))
for g,C in(('gs4/scriptbinary',AA4Script),('gs5/scriptdata',AA56Script),('gs6/scriptdata',AA56Script)):
    n=w=rt=err=0; grp=collections.Counter(); fs=collections.Counter(); bad=[]
    for p in sorted((G/'gamedesign'/g).iterdir()):
        o=T/g/(p.name+'.txt'); o.parent.mkdir(parents=True,exist_ok=True)
        try:
            C(p).write_txt(o); s=C(o); q=tmp/'x.user.2'; s.write_user2(q); same=q.read_bytes()==p.read_bytes(); rt+=same
            if not same: bad.append(p.name)
        except Exception as e: err+=1; bad.append(p.name+' ERRO '+repr(e)[:80]); 
        if not o.exists(): continue
        t=re.sub(r'(?m)^\{[^}]*\}','',o.read_text('utf-8')); k=pal(t); n+=1;w+=k
        key=re.match(r'[a-z]+\d{0,2}',p.name).group(0); grp[key]+=k; fs[key]+=1
    print('##',g,'arquivos',n,'palavras',w,'ida-e-volta identica',rt,'erros',err); print(sorted(grp.items())); print('dif:',len(bad),bad[:8])
