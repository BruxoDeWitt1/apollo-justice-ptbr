"""Memoria de traducao: reaproveita frases identicas ja traduzidas.
memoria.py mostra X Y ...    -> imprime so o que falta traduzir (repetidas aparecem como N~)
memoria.py completa X Y ...  -> preenche em traducao/gs4/X.txt as repetidas que faltarem"""
import re, sys
from pathlib import Path
sys.stdout.reconfigure(encoding='utf-8')
B = Path(__file__).resolve().parent.parent; O = B/'trabalho/gs4'; T = B/'traducao/gs4'
def le(p):
    return {int(m[1]): m[2] for m in re.finditer(r'^(\d+)=(.*)$', p.read_text('utf-8'), re.M)} if p.exists() else {}
def cabs(p):
    c = {}; h = ''
    for l in p.read_text('utf-8').split('\n'):
        if '# ' in l and '=' in l.split('# ')[0] and re.search(r'# \d+ \S+$', l):
            pass
        m = re.match(r'(\d+)=', l)
        if m: c[int(m[1])] = h
        elif l.startswith('# '): h = l
    return c
nu = lambda s: re.sub(r'\s+', ' ', re.sub(r'[/^]', '', s)).strip()
def serve(s):
    n = nu(s); return len(n) > 14 or not re.search(r'[A-Za-z]', n)
EX, NU = {}, {}
for p in sorted(O.glob('*.txt')):
    o, t = le(p), le(T/p.name)
    for n, s in o.items():
        if n in t and serve(s):
            EX.setdefault(s, t[n]); NU.setdefault(nu(s), t[n])
def acha(s):
    if not re.search(r'[A-Za-z]', s): return s  # borginiano, reticencias, efeitos
    if s in EX: return EX[s]
    if '/' not in s and '^' not in s and nu(s) in NU: return nu(NU[nu(s)])
if __name__ == '__main__':
    for x in sys.argv[2:]:
        for p in sorted(O.glob(x + '*.txt')):
            o, t, c = le(p), le(T/p.name), cabs(p); novo = 0; visto = {}; h = None
            if sys.argv[1] == 'mostra':
                print('=====', p.stem)
                for n, s in o.items():
                    if n in t: continue
                    if c[n] != h: h = c[n]; print(h)
                    if acha(s): print(f'{n}~{nu(s)[:28]}')
                    elif serve(s) and (s in visto or (nu(s) in visto and '/' not in s and '^' not in s)): print(f'{n}~={visto.get(s, visto.get(nu(s)))}')
                    else: print(f'{n}={s}'); visto.setdefault(s, n); visto.setdefault(nu(s), n)
            else:
                for n, s in o.items():
                    if n not in t and acha(s): t[n] = acha(s); novo += 1
                (T/p.name).write_text('\n'.join(f'{k}={t[k]}' for k in sorted(t)) + '\n', 'utf-8')
                print(p.stem, 'reaproveitadas', novo, 'faltam', [n for n in o if n not in t][:20])
