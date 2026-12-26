"""Grava em arquivos os heredocs de um comando Bash que nao rodou por ser longo demais.
uso: recupera.py <sessao.jsonl> <trecho que identifica o comando>"""
import json, re, sys
from pathlib import Path
achado = None
for l in open(sys.argv[1], encoding='utf-8'):
    if 'tool_use' not in l: continue
    try: d = json.loads(l)
    except ValueError: continue
    c = (d.get('message') or {}).get('content')
    if not isinstance(c, list): continue
    for b in c:
        if isinstance(b, dict) and b.get('type') == 'tool_use' and sys.argv[2] in str((b.get('input') or {}).get('command', '')):
            if 'recupera.py' not in b['input']['command']: achado = b['input']['command']
if not achado: sys.exit('nao achei')
raiz = Path(__file__).resolve().parent.parent / 'traducao' / 'gs4'
for nome, txt in re.findall(r"cat > (sc\w+\.txt|ev\w+\.txt) <<'F'\n(.*?)\nF\n", achado, re.S):
    if (raiz / nome).exists(): print('ja existe', nome); continue
    (raiz / nome).write_text(txt + '\n', 'utf-8'); print(nome, txt.count('\n') + 1)
