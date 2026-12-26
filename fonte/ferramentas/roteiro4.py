"""AA4: exporta roteiro em segmentos limpos e remonta com a traducao.
Marcas: / = pausa/velocidade, ^ = efeito (som/tremor/animacao), [n] = cor, | = quebra fixa (texto centralizado).
uso: roteiro4.py exporta [prefixo...]  |  roteiro4.py monta [prefixo...]"""
import sys,re
from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B/'AJT-Tools'))
from AJTTools.plugins.script.src import AA4Script
SRC=B.parent/'original/natives/stm/gamedesign/gs4/scriptbinary'
MOD=B.parent/'mod/natives/stm/gamedesign/gs4/scriptbinary'
TRAB=B.parent/'trabalho/gs4'; TRAD=B.parent/'traducao/gs4'
FIM={'PAGE','NEXT','NEXT_AUTO','_END_','HALT'}
NOMES={0:'-',1:'???',2:'Phoenix',3:'Policial',4:'Apollo',7:'Phoenix(réu)',8:'Kristoph',10:'Juiz',11:'Payne',12:'Olga',43:'Vários'}
LARG=30; LINHAS=3
def nome(t): return t[1:].split('>')[0].split(',')[0]
def args(t): return [int(x) for x in t[1:].split('>')[0].split(',')[1:]]
def tokens(d): return [x for x in re.findall(r'<[^>]*>|[^<]+',d.replace('\n','')) if x]
def segmentos(tk):
    """lista de (ini,fim) com indices de token que cobrem do 1o ao ultimo texto visivel"""
    out=[];sp=0;cen=False;cur=[];c0=False
    def fecha():
        nonlocal cur
        vis=[k for k in cur if not tk[k].startswith('<') and tk[k].strip()]
        if vis: out.append((vis[0],vis[-1],sp0[0],c0))
        cur=[]
    sp0=[0]
    for i,t in enumerate(tk):
        if t[0]=='<':
            n=nome(t)
            if n in FIM: fecha(); continue
            if n=='NAME': fecha(); sp=args(t)[0]//256; sp0[0]=sp; continue
            if n=='CENTER': cen=bool(args(t)[0])
        else:
            if not cur or not any(tk[k][0]!='<' and tk[k].strip() for k in cur): sp0[0]=sp; c0=cen
        cur.append(i)
    fecha(); return out
def marca(run):
    s=''
    cs=[t for t in run if nome(t)=='COLOR']
    if cs: return '['+str(args(cs[-1])[0])+']'
    return '/' if all(nome(t) in('WAIT','SPEED','WAIT_NOANIM') for t in run) else '^'
def limpa(tk,a,b,cen):
    """-> texto com marcas, lista de grupos de codigos"""
    txt='';runs=[];run=[];esp=''
    for i in range(a,b+1):
        t=tk[i]
        if t=='<b>': esp='|' if cen else ' '
        elif t[0]=='<': run.append(t)
        elif not t.strip(): esp=esp or ' '
        else:
            if t[0]==' ' and not esp: esp=' '
            if run: txt=txt.rstrip(' ') if esp==' ' else txt; txt+=marca(run); runs.append(run); run=[]
            if txt.endswith(' ') and esp==' ': esp=''
            txt+=esp+t.lstrip(' '); esp=''
    assert not run
    return txt,runs
MR=r'\[\d+\]|[/^]'
def quebra(s):
    s=re.sub(r' +',' ',s.strip()); ls=[]
    for par in s.split('|'):
        cur='';vis=0
        for w in par.split(' '):
            v=len(re.sub(MR,'',w))
            if cur and vis+1+v>LARG: ls.append(cur);cur=w;vis=v
            elif cur: cur+=' '+w; vis+=1+v
            else: cur=w;vis=v
        ls.append(cur)
    return ls
def remonta(s,runs,errs,ref,maxl):
    ms=re.findall(MR,s); esp=[marca(r) for r in runs]
    if ms!=esp: errs.append(f'{ref}: marcas {"".join(ms)} != {"".join(esp)} :: {s}'); return None
    ls=quebra(s)
    if len(ls)>maxl: errs.append(f'{ref}: {len(ls)} linhas :: {" | ".join(ls)}')
    for l in ls:
        if len(re.sub(MR,'',l))>LARG: errs.append(f'{ref}: linha longa :: {l}')
    out=[];it=iter(runs)
    for j,l in enumerate(ls):
        if j: out.append('<b>')
        for p in re.split('('+MR+')',l):
            if not p: continue
            if re.fullmatch(MR,p): out+=next(it)
            else: out.append(p)
    return out
def tam(t): return 2+2*len(args(t)) if t[0]=='<' else 2*len(t)
def arquivos(pref):
    return [p for p in sorted(SRC.glob('*.en')) if not pref or any(p.name.startswith(x) for x in pref)]
def exporta(pref):
    tot=0
    for p in arquivos(pref):
        n=0;o=[]
        for ei,e in enumerate(AA4Script(p).entries):
            tk=tokens(e.data); last=None
            for a,b,sp,cen in segmentos(tk):
                if sp!=last: o.append(f'# {ei} {NOMES.get(sp,sp)}'); last=sp
                o.append(f'{n}={limpa(tk,a,b,cen)[0]}'); n+=1
        if n: (TRAB/(p.name.split('.')[0]+'.txt')).write_text('\n'.join(o),'utf-8'); tot+=n
    print('segmentos',tot)
def le(nm):
    f=TRAD/(nm+'.txt'); d={}
    if f.exists():
        for l in f.read_text('utf-8').split('\n'):
            m=re.match(r'(\d+)=(.*)',l)
            if m: d[int(m[1])]=m[2]
    return d
def monta(pref,identidade=False):
    errs=[];feitos=falt=0
    for p in arquivos(pref):
        nm=p.name.split('.')[0]; tr=le(nm)
        if not tr and not identidade: continue
        sc=AA4Script(p);n=0
        for ei,e in enumerate(sc.entries):
            tk=tokens(e.data)
            # alvos de salto por offset -> token
            pos=[0]
            for t in tk: pos.append(pos[-1]+tam(t))
            alvos=[]
            for i,t in enumerate(tk):
                if nome(t)=='JUMP_IF' and False: pass
            for v in e.code_35_values:
                assert v in pos or v>=pos[-1],(nm,ei,v); alvos.append(pos.index(v) if v in pos else None)
            novo=[[t] for t in tk]
            for a,b,sp,cen in segmentos(tk):
                txt,runs=limpa(tk,a,b,cen)
                s=txt if identidade else tr.get(n)
                if s is None: falt+=1; errs.append(f'{nm}:{n} FALTA :: {txt}')
                else:
                    maxl=max(LINHAS,sum(1 for t in tk[a:b] if t=='<b>')+1)
                    r=remonta(s,runs,errs,f'{nm}:{n}',maxl)
                    if r is not None:
                        for k in range(a,b+1): novo[k]=[]
                        novo[a]=r; feitos+=1
                        # <b> finais/iniciais soltos fora do segmento ficam como estavam
                n+=1
            np=[0]
            for g in novo: np.append(np[-1]+sum(map(tam,g)))
            tot=np[-1]
            dif=[tot-(np[x] if x is not None else v) for x,v in zip(alvos,e.code_35_values)]
            e.data=''.join(x for g in novo for x in g)
            e.code_35_diff=dif; e.size=tot
        sob=[k for k in tr if k>=n]
        if sob: errs.append(f'{nm}: ids a mais {sob[:5]}')
        MOD.mkdir(parents=True,exist_ok=True)
        tmp=MOD/(nm+'.tmp.txt'); sc.write_txt(tmp); AA4Script(tmp).write_user2(MOD/p.name); tmp.unlink()
        AA4Script(MOD/p.name)
    print('segmentos montados',feitos,'faltando',falt,'avisos',len(errs))
    for x in errs[:80]: print(' ',x)
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    if sys.argv[1]=='exporta': exporta(sys.argv[2:])
    elif sys.argv[1]=='identidade': monta(sys.argv[2:],True)
    else: monta(sys.argv[2:])
