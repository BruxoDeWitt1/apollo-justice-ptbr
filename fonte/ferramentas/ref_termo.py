import sys,re
from pathlib import Path
R=Path(__file__).resolve().parent.parent/'ref_pw/txt'; n=int(sys.argv[1]); sys.stdout.reconfigure(encoding='utf-8'); U={}
for u in sorted(R.rglob('*_u.txt')):
    g=lambda p:dict(re.findall(r'^\[(\d+:?\d*)\] (.*)$',p.read_text(encoding='utf-8'),re.M)); U[u.stem]=(g(u),g(u.with_name(u.name.replace('_u.','_b.'))))
for t in sys.argv[2:]:
    k=0; print('##',t); vis=set()
    for s,(a,b) in U.items():
        for i,x in a.items():
            m=re.search(t,x)
            if m and i in b and b[i] not in vis and k<n: vis.add(b[i]); k+=1; print('  ',x[max(0,m.start()-45):m.end()+45],' => ',b[i][:130])
