# AA6: fundo da vila = arte do AA5 (vila5.py) onde os dois jogos sao iguais; no resto confere
from cen import *
D=B/'ref_nomes/png'; o=lambda g,i:np.array(Image.open(next(D.glob(f'*{g}_bg0100_{i}_bm*.en.png'))).convert('RGBA')).astype(float)
for i in ('00','01'):
    a,b=o('gs5',i),o('gs6',i); t=np.array(Image.open(next(SAI.glob(f'*gs5_bg0100_{i}_bm*.png'))).convert('RGBA')).astype(float)
    ch=np.abs(t-a).max(-1)>3; dif=np.abs(a-b).max(-1)>12; print(i,'mudado',ch.sum(),'com diferenca entre jogos',(ch&dif).sum()); lb,k=nd.label(nd.binary_dilation(ch&dif,iterations=6)); print([(s[1].start,s[0].start,s[1].stop,s[0].stop) for s in nd.find_objects(lb)][:20])
    m=nd.gaussian_filter(nd.binary_dilation(ch).astype(float),.6)[...,None]; r=b*(1-m)+t*m; r=np.where(ch[...,None],t,r); n=next(D.glob(f'*gs6_bg0100_{i}_bm*.en.png')).name; Image.fromarray(np.clip(r+.5,0,255).astype('uint8')).save(SAI/n)
import vila5; vila5.N0='gs6_bg0100_00_bm_nomip'; PRE.clear(); sal(vila5.N0,vila5.rua())
