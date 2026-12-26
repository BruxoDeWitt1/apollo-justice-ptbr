import glob,re
def ler(ps):
    d={}
    for p in ps:
        a=None
        for l in open(p,encoding='utf8').read().splitlines():
            if l.startswith('@'): a=l
            else:
                m=re.match(r'(\d+)=(.*)',l)
                if m and a: d[(a,int(m[1]))]=m[2]
    return d
en=ler(sorted(glob.glob('trabalho/lotes6/[0-9][0-9][0-9].txt')))
pt=ler(sorted(glob.glob('trabalho/lotes6/t[0-9]*.txt'))); 
n=0
for k,v in en.items():
    if not k[0].startswith('@m:') or k not in pt: continue
    w=pt[k]
    a,b=v.split('|'),w.split('|')
    la,lb=max(map(len,a)),max(map(len,b))
    if len(b)>len(a) or lb>max(la*1.35,la+6): print(k[0][3:],k[1],len(a),la,'->',len(b),lb,'::',v[:90],'=>',w[:110]); n+=1
print(n)
