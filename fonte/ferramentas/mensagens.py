"""MSG: exporta textos unicos em ingles e aplica traducao na coluna English. | = quebra de linha.
uso: mensagens.py exporta | monta"""
import sys,re
from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B/'AJT-Tools'))
from AJTTools.plugins.msg.src import importMSG,exportMSG
G=B.parent/'original/natives/stm'; MOD=B.parent/'mod/natives/stm'; TRAB=B.parent/'trabalho/msg'; TRAD=B.parent/'traducao/msg'
sys.stdout.reconfigure(encoding='utf-8')
EN=1
def cod(s): return s.replace('\r\n','|').replace('\n','¶')
def dec(s): return s.replace('|','\r\n').replace('¶','\n')
def uniq(m):
    u=[]
    for e in m.entrys:
        s=e.langs[EN]
        if s.strip() and s not in u: u.append(s)
    return u
tags=lambda s:sorted(re.findall(r'<[^>]*>|\{[^}]*\}',s))
def carrega(nm):
    f=TRAD/(nm+'.txt')
    if not f.exists(): return {}
    return {int(a[1]):a[2] for a in (re.match(r'(\d+)=(.*)',l) for l in f.read_text('utf-8').split('\n')) if a}
if __name__=='__main__':
    TM={}
    for p in sorted(G.rglob('*.msg.22')):
        t=carrega(p.name.split('.')[0])
        if t:
            for i,x in enumerate(uniq(importMSG(str(p)))):
                if i in t: TM.setdefault(x,t[i])
    for p in sorted(G.rglob('*.msg.22')):
        nm=p.name.split('.')[0]; m=importMSG(str(p)); u=uniq(m)
        if sys.argv[1]=='exporta':
            if any('|' in s or '¶' in s for s in u): print('pulado',nm); continue
            if u: (TRAB/(nm+'.txt')).write_text('\n'.join(f'{i}={cod(s)}' for i,s in enumerate(u)),'utf-8')
            continue
        if '_develop' in str(p) or 'creditlist' in nm or not any(s in TM for s in u): continue
        t0=carrega(nm); t={i:t0.get(i,TM.get(x)) for i,x in enumerate(u) if i in t0 or x in TM}
        if [k for k in t0 if k>=len(u)]: print('A MAIS',nm)
        mp={}
        for i,s in enumerate(u):
            if i not in t:
                if t0 and re.search('[a-z]{3}',s): print('FALTA',nm,i,cod(s)[:60])
                continue
            mp[s]=dec(t[i])
            if tags(s)!=tags(t[i]): print('TAGS',nm,i,cod(s)[:80],'->',t[i][:80])
            if '|' in cod(s) or len(s)>25:
                lo=max(map(len,s.split('\r\n'))); ln=max(map(len,t[i].split('|')))
                if ln>max(lo*1.25,lo+6) or t[i].count('|')>cod(s).count('|'): print('LARGO',nm,i,lo,ln,t[i][:90])
        for e in m.entrys: e.langs[EN]=mp.get(e.langs[EN],e.langs[EN])
        o=MOD/p.relative_to(G); o.parent.mkdir(parents=True,exist_ok=True); exportMSG(m,str(o)); importMSG(str(o)); print('ok',nm,len(mp),'/',len(u))
