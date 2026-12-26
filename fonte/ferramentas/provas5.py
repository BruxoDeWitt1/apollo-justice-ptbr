# miniaturas e objetos das provas do AA5 (512 px)
from rotulos5 import *
INK=W/'Inkfree.ttf'; SP=W/'segoeprb.ttf'; SPL=W/'segoepr.ttf'
def mini():
    R('item0_11_2',[((228,188,288,210),['MALETA'],{'cap':11,'w':56,'d':2})])
    T={'d':2}; CP2=['Câmara','Proibida']
    for n,z in (('item1_05_0',.9),('item1_05_1',.62)): R(n,[((288,134,398,177),CP2,{**T,'cap':13}),((274,237,412,263),['Sala da Raposa'],{**T,'cap':13}),((109,348,168,366),['Vestíbulo'],{**T,'cap':9,'tudo':1}),((268,275,340,296),['Duto de Ar'],{**T,'cap':10.5,'thr':z})])
    R('item1_15_0',[((208,256,312,296),['Vestíbulo'],{**T,'cap':21,'w':136}),((325,192,420,212),['Escritório'],{**T,'cap':11}),((346,211,402,232),['do Caseiro'],{**T,'cap':11,'w':70,'c':(379,222)})])
    c=[((338,240,411,269),['Preparo','da Comida'],{**T,'cap':8.2}),((426,240,471,269),['Sala de','Descanso'],{**T,'cap':8,'w':47}),((352,293,476,314),['Corredor dos Func.'],{**T,'cap':10,'w':116})]
    R('item2_03_1',c); R('item2_03_2',c+[((390,130,444,171),['Sala dos','Func.'],{**T,'cap':10.5})])
    R('item3_28_0',[((222,156,296,180),['Tela'],{**T,'cap':13}),((308,141,368,194),['Sala de','Áudio'],{**T,'cap':11,'w':50}),((114,262,221,287),['Acusação'],{**T,'cap':12.5}),((303,262,381,287),['Defesa'],{**T,'cap':12.5}),((52,174,145,196),['Professores'],{**T,'cap':11}),((62,197,160,219),PR5,{**T,'cap':11}),((370,174,463,195),['Professores'],{**T,'cap':11}),((357,197,456,219),['(Prof.ª Corte)'],{**T,'cap':11})])
    g={'thr':.86,'cap':7.6,'d':2}
    R('item4_06_0',[((275,120,400,146),['Prédio Principal'],{**T,'cap':13}),((39,142,167,164),['Plataforma 1'],{**T,'cap':13}),((119,171,162,203),['Nível','Superior'],g),((134,199,179,214),['Escada'],{**T,'cap':8.5}),((119,238,162,264),['Nível','Médio'],g),((119,310,162,342),['Nível','Inferior'],g),((191,250,283,284),CP,{**T,'cap':9.5}),((326,254,393,279),['Embarque'],{**T,'cap':11,'w':72}),((325,357,399,379),['Abrigo'],{**T,'tudo':1,'cap':12})])
PR5=['(Prof. Meyos)']
def objetos():
    for n,b,c in (('item0_04_0',(332,252,496,328),(415,290)),('item0_04_1',(308,238,460,296),(384,268))): R(n,[(b,['Culpado!'],{'tudo':1,'cap':33,'w':146 if b[0]==332 else 130,'ang':-8,'c':c,'fonte':SP,'d':3,'traco':.04})])
    R('item1_18_0',[((215,55,445,190),['Superstições','da Vila'],{'tudo':1,'poli':[(256,62),(436,120),(402,182),(228,126)],'c':(335,121),'cap':23,'w':168,'ang':19,'fonte':INK,'traco':.07,'d':3,'entre':1.5,'thr':.5})])
    a=abre(nome('item1_27_0')); L=[[(199,116),(190,149),(178,182)],[(157,237),(147,270),(136,302)]]
    for ps,ls,an in zip(L,[['Se dá valor à vida de quem ama,','una o Vale das Nove Caudas','à Cidade Tenma.'],['Não fale desta ameaça a ninguém.','Se falar, pode considerar morta','a pessoa que você ama.']],(4,5.4)):
        for i,(p,t) in enumerate(zip(ps,ls)):
            x,y=p; e=(np.cos(np.deg2rad(an)),np.sin(np.deg2rad(an))); n=(-e[1],e[0]); q=[(x-6,y-11),(x+236*e[0],y+236*e[1]-11),(x+236*e[0],y+236*e[1]+13),(x-6,y+13)]
            a=R('item1_27_0',[((int(x-8),int(y-14),int(x+240),int(y+42)),[t],{'poli':q,'c':(x,y+1),'alin':'e','cap':9.2,'w':232,'ang':an,'fonte':W/'georgiab.ttf','cis':.15,'d':2})],grava=False,a=a)
    salva(nome('item1_27_0'),a)
    R('item2_14_0',[((76,245,270,308),['Sasha Buccaneri'],{'poli':[(76,282),(264,247),(270,277),(80,306)],'ang':-9,'cap':18.5,'w':192,'claro':1,'tudo':1,'thr':.42,'c':(173,277),'d':2,'traco':.02}),((290,310,478,362),['Aquário Vento em Popa'],{'poli':[(290,342),(476,310),(480,332),(294,364)],'ang':-9.2,'cap':13,'w':184,'c':(384,337),'d':2,'traco':.06,'thr':.93,'tudo':1})])
    R('item2_13_0',[((195,48,345,210),['A Baleia','Assassina','Assassina'],{'poli':[(252,40),(345,66),(318,210),(192,180)],'ang':17,'cap':25,'w':122,'c':(272,125),'fonte':SP,'claro':1,'traco':.03,'d':3,'entre':1.45,'thr':.4}),((208,336,356,412),['Norma de Pluma'],{'poli':[(214,338),(356,382),(350,412),(206,364)],'ang':17.5,'cap':14,'w':146,'c':(282,374),'claro':1,'d':3,'thr':.4})])
    R('item2_15_0',[((155,138,380,190),['RECEITA'],{'tudo':1,'poli':[(156,146),(378,148),(378,186),(158,186)],'cap':29,'w':190,'ang':2,'c':(267,166),'fonte':W/'arialbd.ttf','claro':1,'d':3,'thr':.5})])
    R('item3_06_0',[((175,86,436,236),['Roteiro da Simulação'],{'tudo':1,'poli':[(206,93),(426,157),(400,226),(172,160)],'cap':33,'w':212,'ang':17,'c':(306,160),'fonte':W/'framd.ttf','cis':.25,'d':3,'thr':.45})])
    R('item3_23_0',[((135,195,358,292),['Usar'],{'poli':[(140,200),(352,200),(350,284),(140,292)],'cap':66,'w':205,'ang':-3,'c':(246,246),'fonte':SP,'d':4,'cor':(190,10,10),'verm':1})])
    R('item4_29_0',[((118,268,336,334),['ESCADA DE','EMERGÊNCIA'],{'cap':22,'w':178,'ang':-.8,'c':(228,300),'fonte':W/'arialbd.ttf','d':2,'entre':1.5})])
    R('item3_16_0',[((150,158,252,202),['Outubro'],{'cap':16,'w':96,'ang':-13,'c':(204,180),'fonte':INK,'traco':.05,'d':2,'thr':.55}),((162,200,282,250),['Heitor 120'],{'cap':16,'w':112,'ang':-13,'c':(222,225),'fonte':INK,'traco':.05,'d':2,'thr':.55})])
if __name__=='__main__': mini(); objetos()
