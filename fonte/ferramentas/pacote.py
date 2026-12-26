# monta mod/re_chunk_000.pak.patch_002.pak e confere tudo
import sys,struct,zlib,io,contextlib
from pathlib import Path
B=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(B/'ferramentas/AJT-Tools'))
from AJTTools.plugins.pak.src.Pak import build_pak_from_dir,get_mmh3_hashes
G=Path(r'C:\Program Files (x86)\Steam\steamapps\common\Apollo Justice Ace Attorney Trilogy'); OUT=B/'mod/re_chunk_000.pak.patch_002.pak'
def tab(p):
    f=open(p,'rb'); h=f.read(16); m,v,n,_=struct.unpack('<4sIII',h); t=f.read(48*n); return {struct.unpack('<II',t[48*i:48*i+8]):struct.unpack('<QQQQ',t[48*i+8:48*i+40]) for i in range(n)},v
with contextlib.redirect_stdout(io.StringIO()): build_pak_from_dir(B/'mod',OUT)
T,v=tab(OUT); orig={}
for p in sorted(G.glob('*.pak')): print(p.name,p.stat().st_size); 
for n in ('re_chunk_000.pak','re_chunk_000.pak.patch_001.pak'):
    t,_=tab(G/n); orig.update({k:n for k in t}) 
F=[x for x in (B/'mod/natives').rglob('*') if x.is_file()]; data=OUT.read_bytes(); falta=0
for x in F:
    k=get_mmh3_hashes('natives/'+x.relative_to(B/'mod/natives').as_posix()); o,c,u,fl=T[k]; b=data[o:o+c]; b=zlib.decompress(b,-15) if fl&1 else b
    assert b==x.read_bytes(),x
    if k not in orig: falta+=1; print('NAO EXISTE NO JOGO',x.relative_to(B/'mod/natives'))
print('versao',v,'arquivos',len(F),len(T),'sem par no jogo',falta,'tamanho',OUT.stat().st_size)
