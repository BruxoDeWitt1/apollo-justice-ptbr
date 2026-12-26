# linguas2.py REGEX PASTA [i/n]: todas as linguas das texturas -> ref_nomes/PASTA/NOME.LINGUA.png (so leitura no jogo)
import sys,re,struct,zlib,tempfile
from pathlib import Path
import mmh3,zstd
B=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(B/'ferramentas/AJT-Tools'))
from AJTTools.plugins.tex.src import Tex
G=Path(r"C:\Program Files (x86)\Steam\steamapps\common\Apollo Justice Ace Attorney Trilogy"); O=B/'ref_nomes'/sys.argv[2]; O.mkdir(exist_ok=True); PAD=re.compile(sys.argv[1]); i,n=map(int,(sys.argv[3] if len(sys.argv)>3 else '0/1').split('/'))
L=sorted(l.lower() for l in (B/'ferramentas/AJT-Tools/AJ_AAT_STM_Release.list').read_text('utf-8').split('\n') if '.tex.' in l and PAD.search(l.lower()) and 'streaming/' not in l); L=L[i::n]
h={mmh3.hash(l.encode('utf-16-le'),seed=0xffffffff,signed=False):l for l in L}; c=0
for pak in ["re_chunk_000.pak","re_chunk_000.pak.patch_001.pak"]:
    with open(G/pak,'rb') as f:
        k=struct.unpack('<4sIII',f.read(16))[2]; T=f.read(48*k)
        for j in range(k):
            lo,up,off,cs,ds,fl,ck=struct.unpack_from('<IIqqqqq',T,48*j); p=h.get(lo)
            if not p: continue
            a,_,b=p.rpartition('/')[2].partition('.tex.719230324'); o=O/f"{a}{b or '.ja0'}.png"
            if o.exists() and '001' not in pak: continue
            f.seek(off); d=f.read(cs); d=zlib.decompress(d,-15) if fl&1 else zstd.decompress(d) if fl&2 else d
            t=Path(tempfile.gettempdir())/f'lg{i}_{a}.tex'; t.write_bytes(d); Tex(t).export_file(o); t.unlink(); c+=1
print(i,c)
