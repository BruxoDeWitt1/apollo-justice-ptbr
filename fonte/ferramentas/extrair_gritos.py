"""Extrai do jogo (somente leitura) textos, fontes e midia em ingles. Patches posteriores prevalecem."""
import sys, re, struct, zlib, collections
from pathlib import Path
import mmh3, zstd
BASE=Path(__file__).resolve().parent
JOGO=Path(r"C:\Program Files (x86)\Steam\steamapps\common\Apollo Justice Ace Attorney Trilogy")
OUT=BASE.parent/"ref_gritos"
LING=r'\.(ja|de|fr|ko|zhcn|zhtw)$'
def quer(p):
    return bool(re.search(r'06_effect/(uv_)?(etc|minuku)|12_cutin/|14_bigfont/|cellanimation/etc01|prefab/cell/etc01',p)) and not re.search(r'\.(ja|ko|zhcn|zhtw)$',p)
def _x(p):
    if re.search(LING,p): return False
    return '.msg.' in p or '.oft.' in p or p.endswith('.en') or '/scriptbinary/' in p or '/scriptdata/' in p
h={mmh3.hash(l.lower().encode('utf-16-le'),seed=0xffffffff,signed=False):l.lower() for l in (BASE/'AJT-Tools/AJ_AAT_STM_Release.list').read_text('utf-8').split('\n') if l}
tot=collections.Counter(); inv=[]
for pak in ["re_chunk_000.pak","re_chunk_000.pak.patch_001.pak"]:
    with open(JOGO/pak,'rb') as f:
        _,_,n,_=struct.unpack('<4sIII',f.read(16))
        ents=[struct.unpack('<IIqqqqq',f.read(48)) for _ in range(n)]
        for lo,up,off,cs,ds,fl,ck in ents:
            p=h.get(lo); tot[pak+(' ok' if p else ' desconhecido')]+=1
            if not p: continue
            inv.append(f"{pak}\t{ds}\t{p}")
            if not quer(p): continue
            assert p.startswith('natives/') and '..' not in p
            f.seek(off); d=f.read(cs)
            if fl&1: d=zlib.decompress(d,-15)
            elif fl&2: d=zstd.decompress(d)
            assert len(d)==ds,p
            o=OUT/p; o.parent.mkdir(parents=True,exist_ok=True); o.write_bytes(d); tot['extraidos']+=1
print(dict(tot))
