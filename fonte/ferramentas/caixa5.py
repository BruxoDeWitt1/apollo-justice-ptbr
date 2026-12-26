# AA5: caixa de papelao (Limpa-Crime / Tinta PANDA) e jornal do patio
from cen import *
import fundo6; from PIL import ImageDraw
BG='gs5_bg0300_chr215_box_bm_nomip'; CH='gs5_chr215_box_bm_nomip_eng'
_p=fundo6.pilha
def pilha2(n):
    if 'chr215_box_bm_nomip_eng' not in n: return _p(n)
    ls=['en','de','fr','ja','ko','zhcn','zhtw']; fs=[next(fundo6.LG.glob('gs5_chr215_box_bm_nomip_%s_iml*.png'%{'en':'eng','ja':'jpn'}.get(l,l))) for l in ls]
    return ls,np.stack([np.array(Image.open(f).convert('RGBA')).astype(np.int16) for f in fs])
import cen; cen.pilha=pilha2
KT=F/'fot-kafutechnostd-e.otf'; IT_=W/'trebucbi.ttf'
def T(a,M,cor,b=()):
    for r,c in b: cola(a,nd.gaussian_filter(borda(M,r),.5),c)
    return cola(a,M,cor)
def g_(a,b): guarda(a,(slice(b[1],b[3]),slice(b[0],b[2])))
def curva(sh,V):
    """estrela: V=[ponta,cintura,ponta,...] ligadas por curvas; devolve mascara suave"""
    k=6; x0,y0=[int(min(p[q] for p in V))-8 for q in(0,1)]; x1,y1=[int(max(p[q] for p in V))+8 for q in(0,1)]; im=Image.new('L',((x1-x0)*k,(y1-y0)*k)); L=[]; n=len(V)
    for i in range(0,n,2):
        a,b,c=[np.array(V[(i+q)%n],float) for q in(0,1,2)]
        for t in np.linspace(0,1,16): L.append(tuple(((1-t)**2*a+2*t*(1-t)*b+t*t*c-(x0,y0)+.5)*k))
    ImageDraw.Draw(im).polygon(L,fill=255); m=np.zeros(sh[:2]); m[y0:y1,x0:x1]=np.array(im.resize((x1-x0,y1-y0),Image.BOX))/255; return m
def estrela(a,V,x0):
    M=curva(a.shape,[(x+x0,y) for x,y in V]); d=nd.distance_transform_edt(M>.5); cola(a,nd.gaussian_filter(M,.6),(112,82,26)); cola(a,nd.gaussian_filter(np.clip(d-1.6,0,1),.6),(216,160,46)); return a
AZ=(66,103,160); ou=(214,152,40)
def rot(sh,t,f,O,X,h,**k): return linha(sh,t,f,O,X,h,perp=(.13,-1),**k)
def desl(M,dx,dy): return nd.shift(M,(dy,dx),order=1)
def crime(a,n,x0):
    sh=a.shape; P=lambda *p:[(x+x0,y) for x,y in p]
    pr=lambda v:lum(v)<130
    az=lambda v:((v[...,2]>v[...,0]+18)&(v[...,2]<215))|(lum(v)<130)|((v[...,0]>v[...,2]+108)&(v[...,0]>150))
    am=lambda v:pr(v)|(((v[...,0]>v[...,2]+108)&(v[...,3]>0))); ja=lg(n,'ja') if n==BG else None
    r=pol(a,P((40,236),(350,212),(350,272),(200,300),(40,322)))&~pol(a,P((80,190),(182,190),(182,243),(128,247),(112,240),(80,215)))&~pol(a,P((262,205),(350,205),(350,270),(330,292),(262,292))); a=limpo(n,r,am,3,a=a)
    J=pilha2(base(nm(n)))[1]; J=J[pilha2(base(nm(n)))[0].index('ja')].astype(float); m=nd.gaussian_filter(pol(a,P((270,205),(352,205),(352,293),(276,293))).astype(float),.8)[...,None]; a[...,:3]=a[...,:3]*(1-m)+J[...,:3]*m
    r=pol(a,P((122,500),(122,460),(300,436),(436,425),(476,382),(503,382),(540,405),(566,405),(566,475),(500,520),(350,540),(300,520))); a=limpo(n,r,am,3,a=a)
    estrela(a,[(112,236),(114,262),(89,307),(118,266),(129,247),(120,240)],x0)
    estrela(a,[(317,440),(325,476),(302,481),(324,488),(339,531),(335,488),(356,478),(333,475)],x0); estrela(a,[(490,384),(486,444),(439,446),(481,458),(471,512),(490,462),(523,457),(493,446)],x0)
    r=pol(a,P((40,316),(200,298),(330,286),(430,293),(446,287),(478,287),(503,300),(500,380),(400,428),(300,440),(120,462),(40,470))); a=limpo(n,r,az,3,a=a); g_(a,(x0+30,215,x0+580,510))
    M=rot(sh,'Limpe o seu passado com',IT_,(x0+54,292),(x0+342,264),25,traco=.005); T(a,M,(48,34,30),[(4,(253,248,228))])
    M=rot(sh,'Limpa-Crime',KT,(x0+76,428),(x0+466,379),92,traco=.035); C=borda(M,11); cola(a,nd.gaussian_filter(np.maximum(desl(C,13,8),desl(C,7,4)),.5),ou); cola(a,nd.gaussian_filter(C,.5),AZ); cola(a,M,(255,252,238))
    M=rot(sh,'Tudo brilhando na marra!',IT_,(x0+222,486),(x0+556,449),23,traco=.005); T(a,M,(48,34,30),[(4,(253,248,228))]); 
    # etiqueta
    o=a.copy(); a[697:748,x0+44:x0+324,:3]=np.median(o[699:703,x0+44:x0+324,:3].reshape(-1,3),0); g_(a,(x0+36,690,x0+334,760))
    M=poe(sh,'Perigo:',W/'TCCEB.TTF',x0+47,x0+190,741,34,traco=.02); T(a,M,(214,200,40),[(3.2,(42,34,22))]); T(a,poe(sh,'Tóxico',W/'trebucbd.ttf',x0+200,x0+322,741,34,traco=.02),(190,32,28)); return a
def panda(a,n):
    sh=a.shape; esc_=(38,30,14); PT=(43,30,8)
    vm=lambda v:(v[...,0]>200)&(v[...,1]<215); r=pol(a,[(52,140),(180,90),(212,172),(84,224)]); a=limpo(n,r,vm,3,a=a); g_(a,(30,60,240,250))
    u=(.36,.93); M=np.maximum(linha(sh,'Este lado',W/'framd.ttf',(204,150),(82,197),23,perp=u),linha(sh,'para cima',W/'framd.ttf',(188,117),(68,163),23,perp=u)); cola(a,M,(232,14,14))
    r=pol(a,[(632,275),(772,284),(768,382),(628,374)]); a=limpo(n,r,vm,3,a=a); g_(a,(620,265,785,395)); cola(a,linha(sh,'Frágil',W/'arialbd.ttf',(650,339),(750,346),31,perp=(.07,-1)),(232,14,14))
    es=lambda v:lum(v)<118; r=pol(a,[(505,45),(790,45),(790,235),(505,235)]); a=limpo(n,r,es,3,a=a); g_(a,(500,40,800,240)); IK=W/'Inkfree.ttf'
    M=np.maximum(linha(sh,'NÃO',IK,(556,128),(690,106),46,traco=.035,perp=(.1,-1)),linha(sh,'MEXER!',IK,(562,206),(766,172),47,traco=.035,perp=(.1,-1))); cola(a,nd.gaussian_filter(M,.5),(36,28,16))
    tx=lambda v:(lum(v)<112)|((v[...,2]>v[...,0]-38)&(lum(v)>150)); r=pol(a,[(120,395),(420,360),(775,395),(775,545),(385,548),(352,536),(255,536),(170,470),(120,440)]); a=limpo(n,r,tx,3,a=a); g_(a,(110,350,785,560)); HL=(226,221,205)
    M=linha(sh,'Do branco ao preto!',IT_,(172,421),(420,396),23,traco=.008,perp=(.13,-1)); T(a,M,(22,24,28),[(5,HL)])
    FC=W/'FRADMCN.TTF'; M=np.maximum(linha(sh,'Tinta',FC,(272,531),(374,520),62,traco=.01,perp=(.05,-1)),linha(sh,'PANDA',FC,(386,519),(612,495),86,traco=.02,perp=(.05,-1))); T(a,M,PT,[(6.5,HL)])
    vd=lambda v:lum(v)<72; r=pol(a,[(430,700),(790,700),(790,765),(430,765)]); a=limpo(n,r,vd,3,a=a); g_(a,(420,690,800,770)); cola(a,poe(sh,'Leve 200 frascos',W/'FRADMCN.TTF',545,776,743,24,alin='d',esp=.03),(46,40,14)); return a
def lateral(a,n,x0):
    """faixa lateral amassada: aplica na frente nova a mesma sombra (ajuste local c*frente+b, aprendido das linguas, cada uma no seu encaixe)"""
    ls,A=pilha2(base(nm(n))); A=A[:,:,x0:x0+1024,:3].astype(np.float32); nova=a[:,x0:x0+1024,:3].astype(np.float32)
    if n==CH and x0==0: E_={'en':((.626,0,700.9,0,.95,280),)*2,'de':((.629,-.001,700,-.002,.953,281.74),(.629,-.001,700.05,-.002,.953,278.67)),'fr':((.629,0,700.1,-.003,.953,281.75),(.628,-.001,700.2,-.003,.954,278.62)),'ko':((.629,.001,699.66,-.002,.951,282.8),(.629,0,699.96,-.002,.948,280.72)),'zhcn':((.629,.001,699.58,-.002,.952,282.2),(.629,0,699.68,-.002,.95,279.92)),'zhtw':((.629,.001,699.5,-.002,.951,282.63),(.629,.001,699.5,-.002,.95,280.05))}
    else: d=-.35 if x0==0 and n==BG else 0; E_={'en':((.632,0,699.4+2*d,0,.95,280.28),)*2,**{l:((.6335,-.002,699.25+(d if l[0] in 'kz' else 0),-.0025,.957,271.55),(.634,-.002,699.25+(d if l[0] in 'kz' else 0),-.003,.9575,277.55)) for l in ('de','fr','ko','zhcn','zhtw')}}
    for k in (0,1):
        w=lambda v,l:cv2.warpAffine(cv2.GaussianBlur(v,(0,0),sigmaX=.4,sigmaY=.1),np.array(E_[l][k],float).reshape(2,3)+[[0,0,0],[0,0,256*k]],(1024,1024),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE); I=[i for i,l in enumerate(ls) if l in E_]; D=A[I]; X=np.stack([w(A[i],ls[i]) for i in I]); k_=k*256
        B_=lambda v:cv2.GaussianBlur(v,(0,0),1.6); c=np.ones((1024,1024),np.float32); b=c*0; W_=np.ones(X.shape[:3],np.float32)
        for _ in range(4):
            md=lambda v:B_((v*W_).mean(0))/B_(W_.mean(0)); mx=md(X.mean(-1)); my=md(D.mean(-1)); c=(md((X*D).mean(-1))-mx*my+60)/(md((X**2).mean(-1))-mx*mx+60); b=my-c*mx; e=np.abs(X*c[...,None]+b[...,None]-D).max(-1); W_=1/(1+(cv2.GaussianBlur(e.transpose(1,2,0),(0,0),1).transpose(2,0,1)/10)**2)
        N=w(nova,'en'); E=X[ls.index('en')]; mu=np.abs(N-E).max(-1)>5; mu[:512+k_]=0; mu[768+k_:]=0; mu[:,:817]=0; al=nd.gaussian_filter(nd.binary_dilation(mu,iterations=4).astype(float),.8); al[:512+k_]=0; al[768+k_:]=0; al[:,:819]=0
        out=np.clip(N*c[...,None]+b[...,None],0,255); print('  erro no original %.2f'%np.abs(E*c[...,None]+b[...,None]-A[ls.index('en')])[512+k_:768+k_,820:1020].mean()); q=a[:,x0:x0+1024,:3]; q[:]=q*(1-al[...,None])+out*al[...,None]
    return a
if __name__=='__main__':
    import sys
    if sys.argv[1]=='1': a=en(BG); a=crime(a,BG,0); a=crime(a,BG,1024); a=lateral(a,BG,0); a=lateral(a,BG,1024); sal(BG,a)
    if sys.argv[1]=='2': a=en(CH); a=panda(a,CH); a=crime(a,CH,1024); a=lateral(a,CH,0); a=lateral(a,CH,1024); sal(CH,a)
