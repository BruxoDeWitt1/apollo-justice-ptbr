from festa5 import *
G='gs5_bg0350_bm_nomip_hq'
def p(d,o,n,cs,cd,E,bx,modo='aspecto',**k): return cobre(d,o,n,acha(o,d,cs,cd,E,modo),bx,oc_=k.pop('oc_',False),folga=1,**k)
def grande(N):
    o,n=en(F5),ab(F5); d=en(N); s=d.copy(); H=sift(o,d,(0,0,1024,190)); return cobre(d,o,n,H,(0,0,1024,192),oc_=False,folga=1)
if __name__=='__main__':
    k=sys.argv[1] if (sys:=__import__('sys')) else 0
    if k=='1': salva(nm(G),grande(G))
    if k=='2':
        for N in ('event3_22_0','event3_25_0'): salva(nm(N),grande(N))
    if k=='3':
        N='dtc_move_pic15'; o,n=en(F5),ab(F5); d=en(N); bx=(0,0,1024,192); E=np.arange(.29,.38,.0025); d=p(d,o,n,(4,4,780,185),(200,0,512,75),E,bx); d=p(d,o,n,(240,4,1020,185),(0,250,310,330),E,bx); salva(nm(N),d)
    if k=='4':
        N='dtc_move_pic17'; o,n=en(F1),ab(F1); d=en(N); E=np.arange(.40,.62,.01)
        for cs,cd,bx in (((690,655,1060,772),(320,0,512,90),(640,640,975,775)),((690,655,1060,772),(20,256,285,345),(640,640,975,775)),((522,860,858,950),(300,92,490,155),(515,850,870,970)),((522,860,858,950),(20,350,210,412),(515,850,870,970)),((940,908,1092,966),(245,348,350,408),(930,900,1100,970)),((1245,55,1320,185),(436,178,488,256),(1240,66,1350,125)),((1245,55,1320,185),(160,434,212,512),(1240,66,1350,125)),((1035,33,1160,150),(280,445,355,512),(1020,20,1158,172))):
            e=d.copy(); d=p(d,o,n,cs,cd,E,bx)
            if bx[0]==1240:   # o armario tapa o cartaz: so vale o que fica a esquerda da borda
                X=484 if cd[1]<256 else 206; d[:,X+1:]=e[:,X+1:]; y=202 if cd[1]<256 else 458; d[y:y+22,X,:3]=e[y-2,X,:3]
        salva(nm(N),d)
    if k=='5':
        N='gs5_bg0301_02_bm_nomip'; o=en(N); a=o.copy(); r=pol(a,[(868,281),(927,284),(927,342),(868,336)]); t=lambda v:lum(v)<150; a=limpo(N,r,t,2,a=a); g_(a,(845,230,935,375)); a=pinta_(a,o,linha(a.shape,'Culpado!',W/'Inkfree.ttf',(872,332),(926,322),30,traco=.03),r,cor=(52,26,44)); sal(N,a)
    if k in ('6','7'):
        N={'6':'dtc_move_pic16','7':'event3_24_0'}[k]; M_='gs5_bg0301_02_bm_nomip'; o,n=en(M_),ab(M_); d=en(N); bx=(850,275,935,350)
        salva(nm(N),p(d,o,n,(858,262,928,362),(405,280,460,360) if k=='6' else (1700,300,1800,450),np.arange(.4,.8,.01),bx,'aspecto') if k=='6' else p(d,o,n,(866,282,927,362),(1755,310,1842,482),np.arange(.8,1.2,.02),bx))
    if k=='8':
        N='event3_23_0'; o,n=en(F3),ab(F3); d=en(N); E=np.arange(1.4,2.1,.02)
        d=p(d,o,n,(1050,850,1108,1000),(872,0,1005,310),E,(1030,740,1120,880)); d=p(d,o,n,(1158,850,1230,1005),(1036,0,1178,312),E,(1150,740,1245,920)); salva(nm(N),d)
