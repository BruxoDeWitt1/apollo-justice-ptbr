# Mapas/plantas do AA4 (gui/gs4/04_cutscene/drawing/source/*.gui): o layout guarda uma copia fixa do rotulo em
# ingles que o jogo desenha por baixo do texto vindo de gs4_ui.msg. Repõe essa copia com o texto em portugues.
# Os textos novos vao no fim do arquivo e so os ponteiros dos elementos mudam (elementos e tabela *_Message).
import re,struct,sys
from pathlib import Path
B=Path(__file__).resolve().parent.parent
O=B/'original/natives/stm/gui/gs4/04_cutscene/drawing/source'; M=B/'mod/natives/stm/gui/gs4/04_cutscene/drawing/source'
M.mkdir(parents=True,exist_ok=True)
def tab(p): return dict(l.split('=',1) for l in p.read_text('utf-8').splitlines() if '=' in l)
EN=tab(B/'trabalho/msg/gs4_ui.txt'); PT=tab(B/'traducao/msg/gs4_ui.txt')
chave=lambda s:s.strip().replace('\r\n','|').replace(' ','').lower()
K={chave(v):PT[k] for k,v in EN.items() if k in PT and v.strip()}
tot=0
for f in sorted(O.glob('*.gui.620035.en')):
    d=bytearray(f.read_bytes())
    S={m.start():m.group()[:-2].decode('utf-16-le') for m in re.finditer(rb'(?:(?:[\x20-\x7e\r\n]|[\xa0-\xff])\x00){2,}\x00\x00',d) if m.start()%2==0}
    refs={}
    for i in range(0,len(d)-7,8):
        v=struct.unpack_from('<Q',d,i)[0]
        if v in S: refs.setdefault(v,[]).append(i)
    tabela={i+0x20 for o,s in S.items() if s.endswith('_Message') for i in refs.get(o,[])}
    novos=[]
    for o,s in S.items():
        if o not in refs or chave(s) not in K: continue
        pt=K[chave(s)]
        for i in refs[o]:
            pass  # agora troca tambem a tabela *_Message
            while len(d)%8: d.append(0)
            n=len(d); d+=pt.replace('|','\r\n').encode('utf-16-le')+b'\0\0'; struct.pack_into('<Q',d,i,n)
            novos.append((s.replace('\r\n','|'),pt))
    while len(d)%8: d.append(0)
    if novos:
        (M/f.name).write_bytes(d); tot+=1
        print(f.name,len(f.read_bytes()),'->',len(d),novos)
    else: print(f.name,'sem rotulos')
print('arquivos',tot)
