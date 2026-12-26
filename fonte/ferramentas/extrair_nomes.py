# extrai (so leitura) as texturas do AA4 onde pode haver nomes desenhados -> ref_nomes/natives + ref_nomes/png + folhas
import sys,re,struct,zlib
from pathlib import Path
import mmh3,zstd
B=Path(__file__).resolve().parent.parent; sys.path.insert(0,str(B/'ferramentas/AJT-Tools'))
from AJTTools.plugins.tex.src import Tex
from PIL import Image,ImageDraw
G=Path(r"C:\Program Files (x86)\Steam\steamapps\common\Apollo Justice Ace Attorney Trilogy"); O=B/'ref_nomes'
PAD=re.compile(sys.argv[1]); TAG=sys.argv[2]
L=[l.lower() for l in (B/'ferramentas/AJT-Tools/AJ_AAT_STM_Release.list').read_text('utf-8').split('\n') if l]
L=[l for l in L if PAD.search(l) and '.tex.' in l and not re.search(r'\.(ja|de|fr|ko|zhcn|zhtw)$',l) and 'streaming/' not in l]
h={mmh3.hash(l.encode('utf-16-le'),seed=0xffffffff,signed=False):l for l in L}; ok=[]
for pak in ["re_chunk_000.pak","re_chunk_000.pak.patch_001.pak"]:
    with open(G/pak,'rb') as f:
        n=struct.unpack('<4sIII',f.read(16))[2]; T=f.read(48*n)
        for i in range(n):
            lo,up,off,cs,ds,fl,ck=struct.unpack_from('<IIqqqqq',T,48*i); p=h.get(lo)
            if not p: continue
            f.seek(off); d=f.read(cs)
            d=zlib.decompress(d,-15) if fl&1 else zstd.decompress(d) if fl&2 else d
            q=O/p; q.parent.mkdir(parents=True,exist_ok=True); q.write_bytes(d); ok.append(p)
ok=sorted(set(ok)); er=0; R=[]
for p in ok:
    o=O/'png'/(p.replace('natives/stm/','').replace('/','__').replace('.tex.719230324','')+'.png'); o.parent.mkdir(exist_ok=True)
    try: Tex(O/p).export_file(o); R.append(o)
    except Exception as e: er+=1; print('erro',p,repr(e)[:80]) if er<4 else 0
print(len(ok),len(R),er)
N=48
for k in range(0,len(R),N):
    im=Image.new('RGB',(1920,1500),(90,90,110)); d=ImageDraw.Draw(im)
    for j,o in enumerate(R[k:k+N]):
        t=Image.open(o).convert('RGBA'); t.thumbnail((236,225)); x,y=j%8*240,j//8*250
        im.paste(t,(x,y),t); d.text((x,y+230),o.stem[-38:],fill='white')
    im.save(O/f'{TAG}{k//N:02}.png')
