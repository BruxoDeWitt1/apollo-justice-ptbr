# AA4: cartas, bilhetes e diario (texto inteiro). Uso: cartas4.py 39|3a|3c|48|5a|63|64|33|34|3e
from liso import *; import sys
from pinta import texto
SP=W/'segoepr.ttf'
def escr(sh,t,O,ang,alt,k=.84,cis=.10,fonte=SP,traco=0,lim=None):
    """linha manuscrita na base O=(x,y), angulo em graus, maiuscula=alt px; lim = largura maxima; so calcula na caixa"""
    _,_,_,cap,w=texto(t,fonte,0,traco); L=w*alt/cap*k; L=min(L,lim) if lim else L; r=np.radians(ang); D=(np.cos(r)*L,np.sin(r)*L)
    x0=int(max(0,min(O[0],O[0]+D[0])-alt*2)); y0=int(max(0,min(O[1],O[1]+D[1])-alt*2.4)); x1=int(min(sh[1],max(O[0],O[0]+D[0])+alt*2)); y1=int(min(sh[0],max(O[1],O[1]+D[1])+alt*1.6)); R=np.zeros(sh[:2]); o=(O[0]-x0,O[1]-y0)
    R[y0:y1,x0:x1]=linha((y1-y0,x1-x0),t,fonte,o,(o[0]+D[0],o[1]+D[1]),alt,0,traco,cis); return R
def pagina(sh,L,alt,ang=0,lim=None,**kw):
    M=np.zeros(sh[:2])
    for i in L: t,x,y=i[:3]; an=i[3] if len(i)>3 else ang; M=np.maximum(M,escr(sh,t,(x,y),an,alt,lim=(lim-x)/np.cos(np.radians(an)) if lim else None,**kw))
    return M
def pil(ts,x,ys): return [(t,x,y) for t,y in zip(ts,ys)]
MAG=['Confio a você a tarefa de','baixar a cortina da minha vida.','Venha no dia 13, às %s.','Deixarei uma arma pronta.','Você vai dar um único tiro','bem no meio da testa.','Você não pode recusar,','e nós dois sabemos o motivo.']
YM=[438,508.6,579,650,720,791,862,932]
T33=['Sr. Trácio Falsetti','Depositei os $100.000','na conta indicada.','Por favor, envie um recibo','assim que confirmar a','transferência.']
T34=['Assine os papéis e mande','no envelope anexo com o','selo anexo em até 3 dias.','Nem preciso lembrar: não','fale disto com ninguém.']
FATE=['Parece que o relógio do Destino','me fará esperar mais um pouco.','...Ao menos, restam menos de','dez breves minutos.','A todos que me apoiaram na','obra da minha vida, deixo','a minha gratidão.','Adeus!']
def diario():
    f=lambda x,y:(380+x*1.4685,130+(y-495)*1.4685); T=['...O soro de hoje já foi posto.','Talvez o último.','Deixo o resto com eles.','O primeiro deve chegar logo.','Este diário pode acabar aqui','ou continuar... mas não muito.','Depende da mão dele.','À minha, só resta','largar esta caneta.']
    P_=[(132,626),(127,683),(118,744),(118,801),(110,858),(97,918),(95,977),(82,1036),(78,1094)]; return [(t,*f(*p),-5.7) for t,p in zip(T,P_)]
C={'39':([('Ao meu querido discípulo, Zak.',557,304)]+pil([t%'23h05' if '%' in t else t for t in MAG],592,YM),44,(545,235,1660,975),1640),
'3a':([('Ao meu querido discípulo, Valant.',557,304)]+pil([t%'23h20' if '%' in t else t for t in MAG],592,YM),44,(545,235,1660,975),1640),
'3c':([('A quem possa interessar:',544,335)]+pil(['Há sete anos, eu, Zak','Gramarye, assassinei meu','mentor, Magnifi Gramarye.','Peço desculpas por meu súbito','sumiço do tribunal, pelo','transtorno causado, e confesso,','por meio desta, o meu crime.'],549,[499,568,639,710,781,852,923]),44,(530,265,1660,965),1620),
'48':(diario(),35,None,None),
'5a':(pil(FATE,823,[292.7,379.8,468.4,555.6,642.7,731.3,818.5,904]),43,(800,215,1500,940),1475),
'63':(pil(FATE,823,[292.7,379.8,468.4,555.6,642.7,731.3,818.5,904]),43,(800,215,1500,940),1475),
'64':(pil(['Cedo todos os direitos sobre','os segredos, a encenação','e a execução da minha','mágica ao beneficiário','abaixo.'],822,[314.5,403,491.7,577,663])+[('Beneficiário: Zak Gramarye',838,840)],43,(805,235,1490,880),1470),
'33':(pil(T33,584,[307,450,596,739,885,1030]),62,(560,200,1700,1080),1650),
'34':(pil(T34,584,[307,454,594,741,885]),62,(560,200,1700,960),1650),
'3e':(pil(['O pedido de entrevista chegou,','como você disse, e estão','investigando o caso.','Juro pela minha vida que não','direi nada sobre você.','Então, por favor, desfaça o "feitiço"','que lançou na minha filha.','Escreverei depois com um','relato.'],653,[202,293,384,473,562,653,744,832,921]),46,(635,140,1720,985),1690)}
def mascara(k,sh=(1280,2176)): L,alt,_,lim=C[k]; return pagina(sh,L,alt,lim=lim)
def limpa_pintas(a,o,k):
    ch=nd.binary_dilation(np.abs(a-o)[...,:3].max(-1)>5,iterations=2)
    if k in('39','3a','3c','3e'):
        d=(lum(nd.median_filter(a,(9,9,1)))-lum(a)); ch&=np.abs(d)>9
        for y in ([460+70.6*i for i in range(8)] if k!='3e' else [237+90*i for i in range(10)]): ch[int(y)-9:int(y)+11]=0
    m=nd.median_filter(a[...,:3],(7,7,1)); a[ch,:3]=m[ch]
def fazer(k):
    n='bg_evt'+k; o=en(n); a=ab(n) if k=='3e' else en(n); sh=a.shape; reg=C[k][2] or [(450,250),(990,200),(1180,560),(1040,1000),(450,1060)]
    R=regiao(sh,reg); l=lum(o); fd=nd.percentile_filter(l[::4,::4],80,21); fd=np.kron(fd,np.ones((4,4)))[:sh[0],:sh[1]]; ink=(l<fd*.62)&R; cor=np.median(o[nd.binary_erosion(ink,iterations=2)][:,:3],0); escuro(a,n,reg,claro=False); limpa_pintas(a,o,k); guarda(a); print(k,cor)
    cola(a,mascara(k)*.97,cor); sal(n,a)
if __name__=='__main__': fazer(sys.argv[1])
