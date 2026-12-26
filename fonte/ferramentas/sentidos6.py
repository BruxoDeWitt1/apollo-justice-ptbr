# AA6: palavras das visoes da Sessao Divinatoria (sense + boke), nomes dos sentidos, "Insight Revised", digitais
from reveste6 import *
G='gs6__3_mg__37_sp__tex__image'; TB=W/'timesbd.ttf'; GE=W/'georgia.ttf'; BO=W/'BOOKOS.TTF'; AR=W/'ARLRDBD.TTF'; CB=W/'comicbd.ttf'; SP=W/'segoeprb.ttf'; CK=W/'ITCKRIST.TTF'; SL=W/'segoeui.ttf'; CE=W/'CENSCBK.TTF'
V={'00':[((0,0,1024,250),['Canção da','Cerimônia'],AR,{'margem':(40,10)}),((0,270,1024,745),['Voz de','menino'],AR,{'alin':(0,1)}),((0,760,1024,1024),['Incenso'],BO,{'girar':-6,'amp':1.2,'traco':.015})],
 '20_00':[((0,0,1024,252),['Passos'],TB,{'wx':.72,'amp':1}),((0,252,1024,510),['Vento'],GE,{'amp':2}),((0,512,1024,760),['Sinos'],BO,{'amp':2}),((0,770,1024,1024),['Água'],W/'georgiab.ttf',{'amp':2,'margem':(0,14)})],
 '20_01':[((0,500,1024,1024),['Incenso'],BO,{'girar':-6,'amp':1.2,'traco':.015})],
 '21':[((0,0,1024,256),['Gingihl'],CK,{'amp':1.5}),((0,256,1024,516),['Tema da Justiceira','Emplumada'],W/'COOPBL.TTF',{'alin':(0,1)}),((0,516,1024,1024),['Pesado'],SP,{'girar':-14,'amp':3,'sig':5,'traco':.03,'thr':175})],
 '40_00':[((0,0,1024,238),['Azedo'],GE,{'amp':1,'thr':185}),((0,250,1024,480),['Uvas'],SL,{'amp':.8,'thr':185}),((0,500,1024,760),['Incenso'],BO,{'girar':-6,'amp':1.2,'traco':.015}),((0,765,1024,1024),['Latido'],CB,{'amp':1.5,'sig':6})],
 '40_01':[((0,0,1024,252),['Passos'],TB,{'wx':.72,'amp':1}),((0,252,1024,510),['Voz de homem'],GE,{'wx':.72,'amp':1.5}),((0,512,1024,770),['Voz do subordinado'],GE,{'wx':.62,'amp':1.5,'margem':(30,0)}),((0,775,1024,1024),['Rugido de leão'],CB,{'amp':2,'margem':(20,0)})],
 '40_02':[((0,0,1024,512),['Estrondo'],W/'ROCKB.TTF',{'amp':2,'girar':-3}),((0,512,1024,1024),['Gargalhada'],BO,{'amp':1.5,'traco':.02,'wx':.85})],
 '40_03':[((0,500,1024,1024),["Grito do av'guerra"],CB,{'amp':2})],
 '41_00':[((0,0,1024,238),['Queimado'],AR,{'amp':2,'thr':185}),((0,242,1024,510),['Choro'],SP,{'traco':.02}),((0,512,1024,1024),['Calor'],GE,{'amp':3,'sig':4,'traco':.02,'thr':175})],
 '41_01':[((0,0,1024,250),['Passos'],TB,{'wx':.72,'amp':1}),((0,450,1024,1024),['Som','metálico'],CE,{'alin':(0,1),'entre':.02,'traco':.012})],
 '':[((0,500,1024,1024),['Dor'],GE,{'amp':3,'sig':4,'girar':-8,'thr':175})]}
def sentidos():
    for k,L in V.items():
        n,a=abre6(G+k+('_sense_iml4' if k else '_iml4')); e=None
        if k: nb,e=abre6(G+k+'_boke_iml4')
        for reg,ls,f,o in L: troca(a,reg,ls,f,extra=[e] if k else None,**{'R':34,**o})
        salva(n,a)
        if k: salva(nb,e)
def nomes():
    n,a=abre6('invest_sense_iml4')
    for b,t in (((0,0,256,130),'Audição'),((256,0,512,130),'Tato'),((0,130,256,310),'Olfato'),((256,130,512,310),'Paladar'),((0,310,256,512),'Visão')): troca(a,b,[t],W/'arial.ttf',R=26,fecha=0,maxcap=22,margem=(12,4))
    salva(n,a)
    n,a=abre6('37_sp__tex__assertion_iml4'); troca(a,(0,0,1024,152),['Revelação Revisada'],W/'GILB____.TTF',thr=150,R=24,margem=(60,0),fecha=1,maxcap=78,wx=.8); salva(n,a)
def digitais():
    n,a=abre6('scd2_text_iml4'); F_=W/'framd.ttf'
    for b,t,o in (((0,0,1500,210),['Digital Identificada'],{'margem':(0,0)}),((0,212,1500,420),['Sem Correspondência'],{'margem':(20,0)})): troca(a,b,t,F_,thr=70,R=22,fecha=0,tex=.1,**o)
    for b,t in (((1835,8,2044,78),['Analisando']),((1848,80,2044,164),['Análise','Concluída']),((1766,164,2010,234),['Seleção']),((1780,238,2000,320),['Aplicar Pó'])): troca(a,b,t,F_,thr=170,R=8,fecha=0,tex=.1,margem=(4,3))
    salva(n,a)
if __name__=='__main__':
    import sys
    for f in sys.argv[1:] or ('sentidos','nomes','digitais'): globals()[f]()
