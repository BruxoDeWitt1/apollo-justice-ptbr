import re,os
from termos6 import en,pt
ev={v:pt[k] for k,v in en.items() if k[0]=='m:gs6_evidence_n' and k in pt}
for k,v in en.items():
    m=re.match(r'(.+?) (added to|updated in|returned|removed)',v)
    if m and k in pt and not k[0].startswith('m:'):
        for n in ev:
            if n in m[1] and ev[n] not in pt[k]:
                print('@'+k[0],k[1],v,'=>',pt[k],'|| menu:',ev[n])
