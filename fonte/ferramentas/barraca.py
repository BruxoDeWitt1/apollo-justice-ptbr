from pinta import *
LET['Á']=_x=Image.new('L',(106,80)); _x.paste(LET['A'].resize((106,60),3),(0,20)); ImageDraw.Draw(_x).polygon([(48,15),(62,0),(80,3),(60,18)],fill=255)
branco=lambda a:(a[...,1]/np.maximum(a[...,0],1)>.40)&(a[...,0]>80)
def faz(n,reg,letras,clip=None,tinta=branco,d=3,ja=True,saida=None):
    a=abre(n); sh=a.shape; R=np.zeros(sh[:2],bool)
    for r in reg: R|=poli(sh,r)
    J=abre(n.replace('.en','')) if ja else None
    o=limpa(a,R,tinta,J if J is not None and J.shape==a.shape else None,d)
    nuc=nd.binary_erosion(tinta(a)&R,iterations=2); cor=regride(a,o,nuc)
    al=np.zeros(sh[:2])
    for l,q in letras:
        if len(q)==4 and not hasattr(q[0],'__len__'): q=[(q[0],q[1]),(q[2],q[1]),(q[2],q[3]),(q[0],q[3])]
        al=np.maximum(al,quad(sh,LET[l],q))
    if clip is not None: al*=poli(sh,clip)
    cola(o,al,cor); salva(n,o); return o
# objeto 3D
n=A+'itm0030__textures__gs4_itm0030-00_iml4.en'
F1=[('N',(212,76,314,156)),('E',(384,76,486,156)),('M',(557,75,665,156)),('A',(730,75,836,156)),('L',(896,76,996,156))]
F2=[('L',(38,284,136,364)),('Á',(210,280,316,364)),('M',(380,283,488,364)),('E',(562,284,664,364)),('N',(742,284,842,364))]
def duas():
    a=abre(n); sh=a.shape; o=a.copy()
    for y0,y1,Ls in((70,160,F1),(278,367,F2)):
        R=caixa(sh,(20,y0,1014,y1)); t=lambda q:q[...,1]/np.maximum(q[...,0],1)>.42; o2=limpa(o,R,t,None,3)
        cor=regride(o,o2,nd.binary_erosion(t(o)&R,iterations=2)); al=np.zeros(sh[:2])
        for l,(x0,y2,x1,y3) in Ls: al=np.maximum(al,quad(sh,LET[l],[(x0,y2),(x1,y2),(x1,y3),(x0,y3)]))
        cola(o2,al,cor); o=o2
    salva(n,o); return o
if __name__=='__main__':
    o=duas(); Image.fromarray(o.astype('uint8')).convert('RGB').crop((0,0,1024,420)).save(B/'ref_nomes/r1.png')
    ox,oy=700,250
    q=lambda *p:[(x+ox,y+oy) for x,y in p]
    reg=[q((422,164),(465,164),(465,236),(422,236)),q((485,164),(600,161),(602,234),(487,238)),q((632,161),(748,158),(750,231),(636,235)),q((758,159),(861,158),(863,225),(762,230)),q((867,157),(961,155),(961,221),(871,224)),q((966,155),(1012,155),(1008,218),(968,220))]
    ls=[('N',q((500,167),(583,164),(584,234),(501,236))),('E',q((648,165),(732,163),(733,229),(651,232))),('M',q((768,163),(854,161),(855,223),(771,226))),('A',q((876,160),(957,158),(959,219),(878,222))),('L',q((982,159),(1056,157),(1058,217),(984,220)))]
    cl=q((0,0),(1013,0),(1014,140),(1009,240),(1000,330),(0,330))
    for b in('bg000d','bg000e','bg0034'):
        o=faz(G+f'02_dtcbg__{b}_iml3.en',reg,ls,cl)
        Image.fromarray(o.astype('uint8')).convert('RGB').crop((1050,350,1850,560)).resize((1200,315)).save(B/f'ref_nomes/r_{b}.png')
