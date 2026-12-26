"""AA5/AA6: roteiro em texto corrido. Pausas, velocidades e efeitos sao recolocados sozinhos.
Marcas visiveis: [ ] = trecho colorido, § = icone de botao, | = quebra fixa. Falas repetidas (mesmo ingles) so aparecem uma vez.
uso: roteiro5.py exporta | monta [prefixo...] | pendentes"""
import sys,re,os,collections
from pathlib import Path
B=Path(__file__).resolve().parent; sys.path.insert(0,str(B/'AJT-Tools'))
from AJTTools.plugins.script.src import AA56Script
from PIL import ImageFont
J=os.environ.get('JOGO','gs5')
SRC=B.parent/f'textos/{J}/scriptdata'; MOD=B.parent/f'mod/natives/stm/gamedesign/{J}/scriptdata'
TRAB=B.parent/f'trabalho/{J}'; TRAD=B.parent/f'traducao/{J}'; TRAB.mkdir(exist_ok=True,parents=True); TRAD.mkdir(exist_ok=True,parents=True)
F=ImageFont.truetype(str(B.parent/'fontes/fot-rodincattleyapro-b.otf'),40)
CORES={'<BLUE>','<RED>','<GREEN>','<WHITE>'}
def px(s): return F.getlength(s)
def toks(t): return re.findall(r'^\{[^}\n]*\}$|<[^>]*>|[^<\n]+|\n',t,re.M)
def segs(tk):
    """(ini,fim,locutor,janela,cor_base,centrado)"""
    out=[];cur=None
    def fecha():
        nonlocal cur
        if cur:
            v=[i for i in range(cur[0],cur[1]) if tk[i][0] not in '<\n' and tk[i].strip()]
            if v:
                pre=tk[cur[0]:v[0]]; cores=[x for x in pre if x in CORES]
                out.append((v[0],v[-1],cur[2],cur[3],cores[-1] if cores else '<WHITE>','<CENTER>' in pre))
        cur=None
    for i,t in enumerate(tk):
        if t.startswith('<MSG,') or re.match('<(MSG_EXAM|TESTIMONY|EXAMINE|EVIDENCE_(GET|UPDATE))',t) or (not cur and t[0] not in '<\n{' and t.strip()):
            if cur: cur[1]=i; fecha()
            a=t[5:-1].split(',') if t.startswith('<MSG,') else ['T' if 'EXAM' in t else 'P' if 'EVID' in t else '-']; cur=[i,i,a[0],a[1] if len(a)>1 else '']
        elif t in('<PAGE>','<_END_>') or (t[0]=='{' and t.endswith('}')):
            if cur: cur[1]=i; fecha()
            if t=='<PAGE>': cur=None
    if cur: cur[1]=len(tk); fecha()
    return out
def limpa(tk,a,b,base):
    """texto visivel com marcas + lista de (pos no texto, grupo, marca)"""
    s='';gr=[];run=[];brk=''
    if base=='<BLUE>' : pass
    for i in range(a,b+1):
        t=tk[i]
        if t=='\n': continue
        if t=='<b>': brk=' ';run.append(t);continue
        if t[0]=='<': run.append(t);continue
        if run:
            g=[x for x in run if x!='<b>']; m=''
            cs=[x for x in g if x in CORES]
            if '<CENTER>' in g or '</CENTER>' in g: m='|'
            elif any(x.startswith('<ICN') for x in g): m='§'
            elif cs: m=']' if cs[-1]==base else '['
            if m=='|': s=s.rstrip()+'|'; gr.append((len(s)-1,g,m)); t=t.lstrip()
            else:
                if m=='[' :
                    if brk: s=s.rstrip()+' '
                    if t.startswith(' '): s=s.rstrip()+' '; t=t.lstrip()
                    gr.append((len(s),g,m)); s+=m
                elif m==']':
                    s2=s.rstrip(); sp=' ' if (s2!=s or brk) else ''
                    s=s2; gr.append((len(s),g,m)); s+=m+sp
                elif m: 
                    if brk: s=s.rstrip()+' '
                    gr.append((len(s),g,m)); s+=m
                else:
                    if g: gr.append((len(s.rstrip()) if brk else len(s),g,''))
                    if brk: s=s.rstrip()+' '
            if s.endswith(' '): t=t.lstrip()
            run=[];brk=''
        s+=t
    s=s.rstrip()
    return s,gr
PONT=re.compile(r'(?:\.{2,}|[.,;:!?…]+|--+|—)["”\')]*')
def classe(p): return 'r' if p.startswith('..') else 'f' if re.search('[.!?]',p) else 'v'
def coloca(en,gr,pt):
    """-> {pos em pt: [grupos]} ; None se marcas diferem"""
    MA=re.compile(r'[\[\]§|]')
    me=[(m.start(),m[0]) for m in MA.finditer(en)]; mp=[(m.start(),m[0]) for m in MA.finditer(pt)]
    if [x[1] for x in me]!=[x[1] for x in mp]: return None
    mapa={e[0]:p[0] for e,p in zip(me,mp)}
    be=[-1]+[x[0] for x in me]+[len(en)]; bp=[-1]+[x[0] for x in mp]+[len(pt)]
    res=collections.OrderedDict(); ult=0
    for pos,g,m in gr:
        if m: q=mapa[pos]
        else:
            k=max(i for i in range(len(be)-1) if be[i]<pos) if pos>0 else 0
            e0,e1,p0,p1=be[k]+1,be[k+1],bp[k]+1,bp[k+1]
            E=[(x.start()+e0,x.end()+e0,classe(x[0])) for x in PONT.finditer(en[e0:e1])]; P=[(x.start()+p0,x.end()+p0,classe(x[0])) for x in PONT.finditer(pt[p0:p1])]
            fr=(pos-e0)/max(1,e1-e0); q=None
            for lado in (1,0):
                at=[j for j,x in enumerate(E) if x[lado]==pos]
                if at and P:
                    j=at[0]; c=E[j][2]
                    if [x[2] for x in E]==[x[2] for x in P]: q=P[j][lado]
                    else:
                        Ec=[x for x in E if x[2]==c]; Pc=[x for x in P if x[2]==c]
                        if len(Ec)==len(Pc): q=Pc[Ec.index(E[j])][lado]
                        else:
                            C=Pc or P; q=min(C,key=lambda x:abs((x[lado]-p0)/max(1,p1-p0)-fr))[lado]
                    break
            if q is None:
                al=p0+fr*(p1-p0); ini=[x.start()+p0 for x in re.finditer(r'(?<=\s)\S|^\S',pt[p0:p1])] or [p0]
                q=min(ini,key=lambda x:abs(x-al))
        q=max(q,ult); ult=q; res.setdefault(q,[]).append((g,m))
    return res
VIS=re.compile(r'[\[\]|]')
def linhas(s,lim):
    out=[];cur=0;i0=0;ls=[]
    for par in re.finditer(r'[^|]+',s):
        ini=par.start(); lin=ini; ultimo=None
        for w in re.finditer(r'\S+',par[0]):
            fim=ini+w.end()
            if ultimo is not None and px(VIS.sub('',s[lin:fim]).replace('§','MMMM'))>lim: out.append(ultimo); ls.append(s[lin:ultimo]); lin=ini+w.start()
            ultimo=fim
        ls.append(s[lin:par.end()])
    return out,ls   # posicoes de quebra (no espaco)
def monta_seg(tk,a,b,base,pt,lim):
    en,gr=limpa(tk,a,b,base); r=coloca(en,gr,pt)
    if r is None: return None,['MARCAS']
    q,ls=linhas(pt,lim); out=[];buf=''
    for i in range(len(pt)+1):
        for g,m in r.get(i,[]):
            if buf: out.append(buf);buf=''
            if m=='|': continue
            out+=g
        if i==len(pt): break
        c=pt[i]
        if c=='|':
            g=[x for x,m in r[i] if m=='|'][0]; 
            if buf: out.append(buf);buf=''
            if '</CENTER>' in g:
                k=g.index('</CENTER>'); out+=g[:k+1]+['<b>','\n']+g[k+1:]
            else: out+=['<b>','\n']+g
        elif c in '[]§': pass
        elif i in q:
            if buf: out.append(buf);buf=''
            out+=['<b>','\n']
        else: buf+=c
    if buf: out.append(buf)
    return out,ls
def ordem():
    fs=sorted(p.name.split('.')[0] for p in SRC.glob('*.en.txt')); k=lambda n:(0 if n.startswith('sce') else 1 if n.startswith('macro') else 2,n)
    return sorted((f for f in fs),key=k)
def abre(n): return toks((SRC/f'{n}.user.2.en.txt').read_text('utf-8-sig'))
def le(n):
    f=TRAD/f'{n}.txt'; d={}
    if f.exists():
        for l in f.read_text('utf-8').split('\n'):
            m=re.match(r'(\d+)=(.*)',l)
            if m: d[int(m[1])]=m[2].rstrip()
    return d
def util(s): return bool(re.search(r'[A-Za-z]',s))
def todos():
    for n in ordem():
        tk=abre(n)
        for i,(a,b,loc,jan,base,cen) in enumerate(segs(tk)): yield n,i,tk,a,b,loc,jan,base,limpa(tk,a,b,base)[0]
if __name__=='__main__':
    sys.stdout.reconfigure(encoding='utf-8'); c=sys.argv[1]; pref=sys.argv[2:]
    if c=='exporta':
        vis=set();O=collections.defaultdict(list);ul=None;ch=0
        for n,i,tk,a,b,loc,jan,base,s in todos():
            if s in vis or not util(s): continue
            vis.add(s)
            if ul!=(n,loc): O[n].append('#'+loc); ul=(n,loc)
            O[n].append(f'{i}={s}'); ch+=len(s)
        for n,l in O.items(): (TRAB/f'{n}.txt').write_text('\n'.join(l),'utf-8')
        print(len(O),'arquivos',sum(len([x for x in l if x[0]!='#']) for l in O.values()),'falas',ch)
    else:
        TM={}
        nz=lambda x:re.sub(r'\s+',' ',x.replace('|',' ')).strip()
        for q in sorted((B.parent/'trabalho/msg').glob(f'*{J}*.txt')):
            rd=lambda f:{int(m[1]):m[2] for m in (re.match(r'(\d+)=(.*)',l) for l in f.read_text('utf-8').split('\n')) if m} if f.exists() else {}
            e=rd(q);t=rd(B.parent/'traducao/msg'/q.name)
            for k,v in t.items():
                if k in e: TM.setdefault(nz(e[k]),nz(v))
        A=list(todos()); T={n:le(n) for n in ordem()}
        for n,i,tk,a,b,loc,jan,base,s in A:
            if i in T[n]: TM.setdefault(s,T[n][i])
        if c=='pendentes':
            f=collections.Counter(n for n,i,tk,a,b,loc,jan,base,s in A if util(s) and s not in TM); print(len(f),sum(f.values())); print(list(f.items())[:40]); sys.exit()
        W=float(os.environ.get('LIM','975')); ntot=falt=0;av=[];por=collections.defaultdict(list)
        for x in A: por[x[0]].append(x)
        MOD.mkdir(parents=True,exist_ok=True)
        for n,xs in por.items():
            if pref and not any(n.startswith(p) for p in pref): continue
            tk=list(xs[0][2]); novo=[[t] for t in tk]; mud=0
            if len(T[n]) and max(T[n])>=len(xs): av.append(f'{n}: ids a mais')
            for _,i,_,a,b,loc,jan,base,s in xs:
                pt=T[n].get(i) or TM.get(s)
                if not pt:
                    if util(s): falt+=1; T[n] and av.append(f'{n}:{i} FALTA :: {s}')
                    continue
                r,ls=monta_seg(tk,a,b,base,pt,W)
                if r is None: av.append(f'{n}:{i} MARCAS :: {s} => {pt}'); continue
                if len(ls)>max(2,s.count('|')+1): av.append(f'{n}:{i} {len(ls)} LINHAS :: {" / ".join(ls)}')
                for k in range(a,b+1): novo[k]=[]
                novo[a]=r; mud+=1
            if mud:
                ntot+=mud; tmp=MOD/(n+'.tmp.txt'); tmp.write_text(''.join(x for g in novo for x in g),'utf-8'); sc=AA56Script(tmp); sc.write_user2(MOD/f'{n}.user.2.en'); tmp.unlink(); AA56Script(MOD/f'{n}.user.2.en')
        print('montadas',ntot,'faltando',falt,'avisos',len(av))
        for x in av[:1200]: print(' ',x)
