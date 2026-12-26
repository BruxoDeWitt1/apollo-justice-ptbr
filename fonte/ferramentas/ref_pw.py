# Texto legivel (pt-BR e en) da trilogia do Phoenix, so para referencia de termos
import struct,re
from pathlib import Path
B=Path(__file__).resolve().parent.parent/'ref_pw'; S=B/'bruto'
def mdt(p):
    b=p.read_bytes(); n=struct.unpack('<H',b[:2])[0]; off=struct.unpack('<%dI'%n,b[4:4+4*n]); out=[]
    for i,o in enumerate(off):
        if o&0x80000000 or o>=len(b): continue
        e=min([x for x in off if x>o and x<len(b)]+[len(b)]); t=struct.unpack('<%dH'%((e-o)//2),b[o:o+(e-o)//2*2]); r='';pg=[]
        for v in t:
            c=v-128
            if c==0x3000: r+=" "
            elif 0xFF01<=c<=0xFF5E: r+=chr(c-0xFEE0)
            elif 32<=c<0x180 or 0x2010<=c<0x2040: r+=chr(c)
            elif v==1: r+=' '
            elif v in(2,7,10,13,45,46): pg.append(r); r=''
        pg.append(r); pg=[re.sub(r'\s+',' ',x).strip() for x in pg]; out.append((i,[x for x in pg if len(x)>2]))
    return out
def txt(p):
    b=p.read_bytes(); return re.findall(r'[\x20-\x7e\xa0-\u024f\u2010-\u2026\u20ac]{3,}',b.decode('utf-16-le','ignore'))
if __name__=='__main__':
    for p in sorted(S.rglob('*_b.*')):
        u=p.with_name(p.name.replace('_b.','_u.')); d=B/'txt'/p.relative_to(S).parent; d.mkdir(parents=True,exist_ok=True)
        if not u.exists(): continue
        for q in(p,u):
            if q.suffix=='.mdt': s='\n'.join(f'[{i}:{j}] {x}' for i,L in mdt(q) for j,x in enumerate(L))
            else: s='\n'.join(f'[{j}] {x}' for j,x in enumerate(txt(q)))
            (d/(q.stem+'.txt')).write_text(s,encoding='utf-8')
