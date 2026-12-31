# Matriz Emocional (AA5 e AA6): textos fixos em ingles dentro das telas kokoro_*.gui, trocados no lugar (mesmo tamanho de arquivo).
# As mensagens em si ficam em traducao/msg/gs5_kokoro_system.txt e gs6_kokoro_system.txt.
from pathlib import Path
# originais: extrair_bruto.py '32_kokoro/kokoro_(main_ui|in)\.gui' x
B=Path(__file__).resolve().parent.parent; D='natives/stm/gui/gs6/3_mg/32_kokoro/'
T={'kokoro_main_ui.gui.620035':[('INFO UPDATE','ATUALIZAÇÃO')],'kokoro_in.gui.620035':[('NOISE LEVEL','RUÍDO'),('BYE BYE','TCHAU')]}
for n,l in T.items():
    d=(B/'ref_nomes'/D/n).read_bytes(); q=len(d)
    for a,b in l:
        x=('\0'+a+'\0').encode('utf-16-le'); assert d.count(x)==1 and len(b)<=len(a); d=d.replace(x,('\0'+b.ljust(len(a),'\0')+'\0').encode('utf-16-le'))
    assert len(d)==q; o=B/'mod'/D/n; o.parent.mkdir(parents=True,exist_ok=True); o.write_bytes(d); print(n,'ok')
