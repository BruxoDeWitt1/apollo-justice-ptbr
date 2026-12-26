# AA6: palavras-chave e verdades do "Raciocinio" (33_combo)
from reveste6 import *
C='gs6__3_mg__33_combo__tex__'; AR=W/'arialbd.ttf'
a_,b_,c_=.62,.82,1.1
K={'sce1_keyword0':[[[('A',a_),('Bonny',c_)],[('cometeu um',b_)],[('erro',1.35)]],[[('O',a_),('Mr. Hat',c_)],[('foi posto no',b_)],[('lugar errado',c_)]]],
 'sce1_keyword1':[[[('O',a_),('sangue',c_),('também',b_)],[('estava no',a_),('lado errado',c_)],[('do caixão',b_)]]],
 'sce2_keyword0':[[[('A',a_),('fonte',c_),('ficou',b_)],[('vermelha',1.3)],[('antes',c_),('do rito',b_)]],[[('A',a_),('fonte',c_),('ficou',b_)],[('vermelha com o',b_)],[("sangue do Fer'vohr",c_)]]],
 'sce2_keyword1':[[[('Ele queria',b_)],[('manter o',a_),('esconderijo',c_)],[('em segredo',c_)]],[[('Usar o',a_),('rito',c_)],[('para',a_),('encobrir',1.25)],[('tudo',c_)]]],
 'sce2_keyword2':[[[('Tingir a',a_),('fonte',c_)],[('com o',a_),('próprio',c_)],[('sangue',1.2)]]],
 'sce3_keyword0':[[[('O Mestre',b_)],[('Tornado',c_),('estava',a_)],[('fazendo',a_),('udon',1.3)]],[[('Havia',b_)],[('soba',1.4)],[('na',a_),('tigela',c_)]]],
 'sce3_keyword1':[[[('A',a_),('soba',1.25),('era',a_)],[('da',a_),('reserva',c_)],[('do mestre',b_)]],[[('O culpado queria',b_)],[('esconder',1.2),('a',a_)],[('massa de udon',c_)]]],
 'sce4_keyword0':[[[('Ainda',b_),('não',1.25)],[('resolvemos',c_)],[('o enigma',b_)]],[[('A',a_),('fundadora',c_),('pode',a_)],[('voltar pela',b_)],[('canalização',1.2)]]],
 'sce4_keyword1':[[[('O',a_),('Orbe da Fundadora',c_)],[('é a',a_),('chave',1.25),('da',a_)],[('revolução?',b_)]],[[('O Inga',b_)],[('não sabia',c_),('o',a_),('nome',c_)],[('da fundadora',b_)]]],
 'sce4_keyword2':[[[("A Ga'ran quer",b_)],[('poder',1.25)],[('espiritual',1.2)]]],
 'sce5_keyword0':[[[('Ele usou a',b_)],[('arma',1.3),('do',a_)],[('crime',1.3)]],[[('O',a_),('Guardião do',c_)],[('Tempo',c_),('foi a',a_)],[('arma do crime',b_)]]]}
def chaves():
    for n,L in K.items():
        k,a=abre6(C+n)
        for i,ls in enumerate(L):
            r=(0,i*1024,2048,i*1024+1024); q=a[r[1]:r[3]]; m=nucleo(q,110,False,3); ys,xs=np.nonzero(m); ex=max(0,1720-(xs.max()-xs.min()))//2; eh=max(0,820-(ys.max()-ys.min()))//2
            troca(a,r,ls,AR,thr=110,claro=False,R=70,fecha=3,amp=1.5,sig=4,tex=2.2,seed=5+i,margem=(ex,eh),entre=.13,vao=.32)
        salva(k,a)
def recorta(t,fonte,tam,traco=0):
    f=ImageFont.truetype(str(fonte),tam); b=f.getbbox(t,anchor='ls',stroke_width=traco); m=Image.new('L',(b[2]-b[0]+8,b[3]-b[1]+8)); ImageDraw.Draw(m).text((4-b[0],4-b[1]),t,font=f,fill=255,anchor='ls',stroke_width=traco); return m,b[1]-4
def verdade(n,L):
    k_,_=abre6(C+n); o=np.zeros((1024,1024,4)); o[...,:3]=255
    for i,t in enumerate(L):
        m,y=recorta(t,W/'timesbd.ttf',400,5); cap=-ImageFont.truetype(str(W/'timesbd.ttf'),400).getbbox('H',anchor='ls')[1]; k=(198 if not any(c in "ÁÉÍÓÚÃÂÊÔ" for x in L for c in x) else 172)/cap; w=min(int(m.width*k*.74),990); m=m.resize((w,int(m.height*k)),Image.LANCZOS); Y=int(236+254*i+y*k); r=np.array(m)*1.; y0=max(0,Y); y1=min(1024,Y+m.height); o[y0:y1,14:14+w,3]=np.maximum(o[y0:y1,14:14+w,3],r[y0-Y:y1-Y])
    salva(k_,o)
def verdades():
    for n,L in {'sce1_truth':['O CULPADO','TROCOU OS LADOS','DO CAIXÃO'],'sce2_truth':['A MORTE DO','KOHNFI FOI','SUICÍDIO'],'sce3_truth':['A ARMA DO CRIME','FOI A MASSA','DE UDON'],'sce4_truth1':["GA'RAN NÃO TEM",'DIREITO AO','TRONO'],'sce4_truth_':['UM MÉDIUM','É NECESSÁRIO','PARA OBTER','O PODER'],'sce5_truth':['O GUARDIÃO','DO TEMPO TINHA','SIDO ATIVADO']}.items(): verdade(n,L)
if __name__=='__main__': 
    import sys
    for f in sys.argv[1:] or ('chaves','verdades'): globals()[f]()
