# AA6: arte plana do poster "Trucy na Terra dos Gramarye" (event1_23_0) refeita com fundo melhor. rodar com LGD=lang
from fundo7 import *
import cartazes6 as c6
from cartazes6 import logo,grad,flat,envelope,F,W
n='event1_23_0'; a=en(n); sh=a.shape
am=lambda v:((v[...,0]>135)&(v[...,1]>125)&(v[...,2]<v[...,0]*.62)&(v[...,1]>v[...,0]*.74))|((v[...,1]>190)&(v[...,2]>140)&(v[...,1]>v[...,2]*.96))
tit=pol(a,[(660,88),(1544,88),(1544,440),(1290,425),(1160,400),(930,392),(840,440),(556,440),(556,190),(650,150)])
a,_=fundo(n,tit,am,9,a)
az=lambda v:((v[...,2]>v[...,0]*2.4)&(v[...,2]>95)&(v[...,1]<115))|(v[...,:3].min(-1)>232)
a,_=fundo(n,caixa(sh,(558,1020,1550,1150)),az,5,a)
wh=lambda v:v[...,:3].min(-1)>228
bon=pol(a,[(930,1175),(1030,1175),(1040,1278),(930,1278)])|pol(a,[(1080,1170),(1175,1170),(1175,1278),(1080,1278)])
a,_=fundo(n,(caixa(sh,(558,1150,930,1262))|caixa(sh,(1176,1150,1550,1262)))&~bon,wh,5,a)
guarda(a)
s=.62; X=lambda v:v*s+408; Y=lambda v:v*s+37
b=[(7,7,(70,225,205),.9),(3.2,1.2,(232,255,236))]; F1=grad((255,250,90),(255,225,20),(215,165,0))
def E(t,xs,tp,bt): m,_,_=flat(t,W/'BERNHC.TTF',.0); return envelope(sh,m,[X(x) for x in xs],[Y(y) for y in tp],[Y(y) for y in bt])
logo(a,E('Terra dos Gramarye',(300,600,900,1200,1500,1775),(225,262,312,335,280,200),(600,556,520,532,575,565)),F1,b,bisel=2.5)
logo(a,E('Trucy na',(480,800,1120),(104,134,168),(258,272,296)),F1,b,bisel=2)
B_=F/'fot-rodincattleyapro-b.otf'
for t,x0,x1,cap,y in (('29',566,646,92,1130),('de abril',654,848,54,1130),('(sáb.)',858,996,50,1130),('–',1012,1052,54,1130),('1',1074,1112,92,1130),('º',1106,1146,64,1106),('de maio',1150,1348,54,1130),('(seg.)',1358,1500,50,1130)):
    logo(a,poe(sh,t,B_,x0,x1,y,cap,traco=.012),(22,66,150),[(5,2,(255,255,255))])
for t,x0,x1,y,al in (('Abertura: 17h',570,850,1183,'e'),('Início do show: 17h30',570,920,1234,'e'),('Antecipado: US$ 30',1180,1535,1183,'d'),('No dia: US$ 33',1200,1535,1234,'d')): logo(a,poe(sh,t,B_,x0,x1,y,29,alin=al,traco=.02),(255,255,255),[(3,5,(70,110,130),.8)])
sal(n,a)
