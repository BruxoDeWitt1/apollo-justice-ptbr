import sys; from cen import *
from PIL import ImageDraw
def tracos(sh,L,w,q=8):
    im=Image.new('L',(sh[1]*q,sh[0]*q)); d=ImageDraw.Draw(im); r=w*q/2
    for l in L:
        p=[((x+.5)*q,(y+.5)*q) for x,y in l]; d.line(p,fill=255,width=int(w*q))
        for x,y in p: d.ellipse((x-r,y-r,x+r,y+r),fill=255)
    return np.array(im.resize((sh[1],sh[0]),Image.BOX)).astype(float)/255
X0,Y0,X1,Y1=1050,850,1350,950
def rec(v,ox=0,oy=0): return v[Y0+oy:Y1+oy,X0+ox:X1+ox,:3].astype(float)
def letras():
    al=lambda l:np.clip((71.5-lum(rec(lg('bg_kinko00',l))))/62,0,1)
    en_,fr=al('en'),al('fr'); m=np.zeros(en_.shape)
    m=tracos(m.shape,[[(1165-X0,886.5-Y0),(1179.5-X0,923-Y0),(1194-X0,886.5-Y0)]],5.8)
    def comp(v):
        l,k=nd.label(v>.3); o=nd.find_objects(l); C=sorted(range(k),key=lambda i:o[i][1].start); C=[c for c in C if (l==c+1).sum()>40]
        return [(o[c][1].start,np.where(nd.binary_dilation(l==c+1,iterations=2),v,0)) for c in C]
    E,F=comp(en_),comp(fr); print(len(E),len(F))
    def poe(g,x):
        nonlocal m; m=np.maximum(m,np.roll(g[1],x-X0-g[0],1))
    poe(F[4],1200); m=np.maximum(m,tracos(m.shape,[[(1240.5-X0,886-Y0),(1240.5-X0,923.5-Y0)]],5.8)); poe(F[3],1247); poe(E[2],1269); poe(F[6],1305)
    return m,en_
def al0(l): return np.clip((71.5-lum(rec(lg('bg_kinko00',l))))/62,0,1)
def banco():
    m,e=letras(); m[:,:1140-X0]=0; e=e.copy(); e[:,:1145-X0]=0
    T=[('bg_kinko00','bg_kinko00',0,0),('bg_kinko0a','bg_kinko00',0,0),('bg_kinko0b','bg_kinko0b',0,0),('bg_kinko0c','bg_kinko0c',0,0),('bg_kinko0d','bg_kinko0c',0,0),('bgki_00','bgki_00',0,0)]
    for n in('ki_03_p_texidx','ki_03_texidx'): T+=[(n,(n,0),KX,KY),(n,(n,0),KX,KY+840)]
    R={}
    for n,b,ox,oy in T:
        if n not in R: R[n]=en(n)
        o=rec(en(n),ox,oy)
        by=oy
        if isinstance(b,tuple): b=b[0]; by=KY
        pl=np.max([rec(lg(b,l),ox,by) for l in('en','fr','de')],0)
        z=nd.binary_dilation(np.min([al0(l) for l in('en','fr','de')],0)>.03,iterations=2); z[:,:1140-X0]=0
        if n in('bg_kinko00','bg_kinko0a','bgki_00'): z=nd.binary_dilation(np.max([al0(l) for l in('en','fr','de')],0)>.02,iterations=3); z[:,:1140-X0]=0; pl[z]=71.5+np.random.default_rng(1).normal(0,.5,(int(z.sum()),1))
        elif n=='bg_kinko0b': pl=np.where(z.any(0)[None,:,None]&True,o,o); q=np.zeros(z.shape,bool); q[28:84,1150-X0:1310-X0]=1; pl=np.where(q[...,None],o[86:90].mean(0)[None],o)
        else:
            t=pl.copy()
            for _ in range(3):
                b2=np.roll(t,(-9,5),(0,1)); t[z]=b2[z]
            pl=t
        far=nd.binary_dilation(e>.02,iterations=14); pl2=np.where(far[...,None],pl,o)
        w=nd.gaussian_filter(nd.binary_dilation(e>.02,iterations=11).astype(float),1.5)[...,None]; w[:,:1138-X0]=0
        c=pl*w+o*(1-w); p=np.clip((lum(pl)-73)/170,0,1)*(n!='bg_kinko0b'); k=e>.97
        cor=np.median(o[k&(p<.05)],0) if (k&(p<.05)).sum()>20 else np.array([9,9,9.])
        BG=np.array([72,72,72.]) if n!='bg_kinko0b' else np.median(pl[60:84,150:220],(0,1))
        dif=((o-pl)*(cor-BG)).sum(-1)/((cor-BG)**2).sum(); xs=np.linspace(0,1,11); v=[]
        for i in range(10):
            s=k&(p>=xs[i])&(p<=xs[i+1]); v.append(np.mean(dif[s]) if s.sum()>8 else np.nan)
        v=np.array(v); print(n,oy,cor,np.round(v,2)); f=1-.95*p
        a=np.clip(m,0,1)
        if cor.max()>120:
            g=lambda s:nd.gaussian_filter(m,s); 
            ge=lambda s:nd.gaussian_filter(e,s); fora=(e<.01)&(p<.1); D=np.stack([ge(2)[fora],ge(4)[fora]],1); w2,*_=np.linalg.lstsq(D,dif[fora],rcond=None); print(' brilho',w2)
            a=np.maximum(a,np.clip(g(2)*w2[0]+g(4)*w2[1],0,1))
        r=c+(a*f)[...,None]*(cor-c if cor.max()>120 else cor-BG); R[n][Y0+oy:Y1+oy,X0+ox:X1+ox,:3]=np.clip(r,0,255)
    for n,a in R.items():
        sal(n,a)
def ache():
    a=lum(rec(en('bg_kinko0c'))).astype(np.float32); z=lum(en('ki_03_texidx')).astype(np.float32)[600:840]; H=cv2.matchTemplate(z,a,cv2.TM_CCOEFF_NORMED); _,v,_,p=cv2.minMaxLoc(H); print('casa',v,p); return p[0]-X0,p[1]+600-Y0
def rot(t,cx,base,cap,xmax=930,font='segoeuiz.ttf',cis=0,esp=0,q=4):
    f=ImageFont.truetype(str(W/font),1000); b=f.getbbox('D',anchor='ls'); z=cap*q/(-b[1]); f=ImageFont.truetype(str(W/font),int(1000*z))
    im=Image.new('L',(1472*q*2,int(cap*q*2.2))); d=ImageDraw.Draw(im); x=1472*q/2; y=int(cap*q*1.5)
    for c in t: d.text((x,y),c,font=f,fill=255,anchor='ls'); x+=f.getlength(c)+esp*q
    a=np.array(im); w=np.flatnonzero(a.any(0)); a=a[:,w[0]:w[-1]+1]; L=min(a.shape[1],xmax*q); a=cv2.resize(a,(L,a.shape[0]),interpolation=cv2.INTER_AREA)
    r=np.zeros((500*q,1472*q),np.uint8); x0=int(cx*q-L/2); y0=int(base*q)-y; A=a[max(0,-y0):]; y0=max(0,y0); r[y0:y0+A.shape[0],x0:x0+L]=A[:500*q-y0]; return r
def etc(q=4):
    from shapely.geometry import Polygon
    from shapely.ops import unary_union
    E=en('etc0019'); r=np.zeros_like(E); red=lambda v:cv2.resize(v,(1472,v.shape[0]//q),interpolation=cv2.INTER_AREA).astype(float)/255
    lin=[]
    for t,c,b in(('Destravado',726,199),('com sucesso',726,427)):
        g=rot(t,c,b,162,900); cs,_=cv2.findContours((g>127).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        P=[Polygon(cv2.approxPolyDP(k,1.6,True)[:,0]).buffer(0) for k in cs if len(k)>20]; u=unary_union([p.buffer(19*q,join_style=2,mitre_limit=1.9) for p in P])
        o=np.zeros_like(g)
        for p in (u.geoms if hasattr(u,'geoms') else [u]):
            cv2.fillPoly(o,[np.array(p.exterior.coords).astype(np.int32)],255)
            for h in p.interiors:
                if Polygon(h).area>300*q*q: cv2.fillPoly(o,[np.array(h.coords).astype(np.int32)],0)
        # miolo das letras abertas o contorno interno
        ho=cv2.dilate(g,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(38*q+1,38*q+1))); o=np.where((ho>0)|(o>0),o,0)
        lin.append((red(g),red(o)))
    AZ=np.array([48,0,248.])
    def pinta(g,o,s=None):
        c=np.zeros(g.shape+(4,)); k=AZ if s is None else AZ+(np.array([236,226,253.])-AZ)*s[...,None]; c[...,:3]=255+(k-255)*g[...,None]; c[...,3]=np.maximum(o,g)*255; return c
    for (g,o),(y0,y1) in zip(lin,((0,226),(227,454))): r[y0:y1]=pinta(g,o)[y0:y1]
    R=[(0,4,306,392,-516),(0,309,613,87,-516),(0,616,945,-220,-516),(0,948,1403,-552,-516),(1,4,306,392,-516),(1,309,613,87,-516),(1,616,945,-220,-516),(1,948,1403,-552,-516)]
    R+=[(k,a,b,d,-975) for k in(0,1) for a,b,d in((4,514,682),(517,1029,169),(1036,1403,-350))]
    LG={l:lg('etc0019',l).astype(float) for l in('en','fr','de')}
    for k,a,b,dx,dy in R:
        y0,y1=((0,226),(227,454))[k]; ya,yb=y0-dy,y1-dy; N=np.zeros((yb-ya,b-a)); D=N.copy()
        for l,v in LG.items():
            if l!='en' and dx==-350: continue
            m=v[y0:y1,a+dx:b+dx]; f=v[ya:yb,a:b]; w=(m[...,3]>250)&(m[...,1]<4)&(f[...,3]>250)&(nd.minimum_filter((m[...,1]<4).astype(np.uint8),3)>0); N+=w*np.clip(f[...,1]/226,0,1); D+=w
        s=nd.gaussian_filter(N,2)/np.maximum(nd.gaussian_filter(D,2),1e-3); ruim=nd.gaussian_filter(D,2)<.05
        for z in(6,14,30):
            s2=nd.gaussian_filter(N,z)/np.maximum(nd.gaussian_filter(D,z),1e-4); s=np.where(ruim,s2,s); ruim=ruim&(nd.gaussian_filter(D,z)<.05)
        s=nd.gaussian_filter(s,1.5); g,o=lin[k]; r[ya:yb,a:b]=pinta(g[y0:y1,a+dx:b+dx],o[y0:y1,a+dx:b+dx],s)
    sal('etc0019',r)
def match():
    n='douitu_texidx'
    Q={'R':('fr',429,52),'e':('fr',627,131),'s':('fr',771,131),'l':('fr',996,1138),'t':('fr',1080,1189),'a':('fr',1174,1229),'r':('fr',467,1226),'u':('fr',842,1226),'d':('en',752,410),'o':('en',288,501),'n':('en',588,498),'c':('en',647,131),'N':('en',16,780),'h':('en',774,41),'m':('en',397,856)}
    S={}
    for l in('en','fr'): v=lg(n,l).astype(float); z=(255-v[...,0])/255*(v[...,3]/255); S[l]=(z,)+nd.label(z>.5,np.ones((3,3)))
    def pega(c):
        l,x,y=Q[c]; z,L,k=S[l]; o=nd.find_objects(L); q=[a for a,b in enumerate(o) if abs(b[1].start-x)<3 and abs(b[0].start-y)<3][0]; b=o[q]; by=[301,665,1029,1399][b[0].stop//364]
        w=np.where(nd.binary_dilation(L==q+1,iterations=2),z,0)[:,b[1].start-2:b[1].stop+2]; g=np.zeros((420,w.shape[1])); y0=by-289; p=w[max(0,y0):by+30]; g[max(0,-y0):max(0,-y0)+p.shape[0]]=p; return g
    r=np.zeros_like(en(n)); H=r.shape[:2]
    for i,t in enumerate(('Resultado','encontrado','Nenhum','resultado')):
        L=[np.pad(cv2.resize(pega(c),None,fx=.795,fy=.93,interpolation=cv2.INTER_AREA),((20,0),(0,0)))for c in t]; esp=min(5,(1036-sum(a.shape[1] for a in L))/(len(L)-1)) ; W_=sum(a.shape[1] for a in L)+esp*(len(L)-1); print(t,W_,esp)
        g=np.zeros(H); x=542-W_/2; y0=[301,665,1029,1399][i]-289
        for a in L:
            X=int(round(x)); aa=a[max(0,-y0):][:H[0]-max(0,y0)]; Y=max(0,y0); g[Y:Y+aa.shape[0],X:X+a.shape[1]]=np.maximum(g[Y:Y+aa.shape[0],X:X+a.shape[1]],aa); x+=a.shape[1]+esp
        o=cv2.resize(cv2.dilate(cv2.resize((g*255).astype(np.uint8),None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(33,33))),(H[1],H[0]),interpolation=cv2.INTER_AREA)/255.
        r[...,:3]=np.where((o>.01)[...,None],255*(1-g[...,None]),r[...,:3]); r[...,3]=np.maximum(r[...,3],o*255)
    sal(n,r)
def comp2():
    n='syougou2_texidx'; r=en(n); H=r.shape; G={}
    TX={'en':'Comparing Comparison complete.','de':'Vergleicht Vergleich abgeschlossen.','fr':'Comparaison Comparaison terminée.'}
    INK=None
    for l,t in TX.items():
        v=lg(n,l).astype(float); k=(v[88:166,:,3]>128)&(v[88:166,:,1]<100); c=np.flatnonzero(np.diff(np.r_[0,k.any(0),0])); C=list(zip(c[::2],c[1::2]))
        for ch,(a,b) in zip(t.replace(' ',''),C): G.setdefault(ch,(k[:,a:b],b-a))
        if l=='en': INK=np.median(v[88:166][k],0); gr=(v[88:166,:,3]>200)&(v[88:166,:,1]>120); VER=np.median(v[88:166][gr],0)
    print({c:g[1] for c,g in G.items()},INK,VER)
    w=33; aj=lambda c:G[c][0] if G[c][1]>31 or G[c][1]<26 else cv2.resize(G[c][0].astype(np.uint8),(G[c][1],78),interpolation=cv2.INTER_NEAREST)>0
    g={c:aj(c) for c in G}; g['d']=aj('b')[:,::-1]; yb=154-88; n_=aj('n')
    u=np.zeros_like(n_); h=np.flatnonzero(n_.any(1)); u[h[0]:h[-1]+1]=n_[h[0]:h[-1]+1][::-1,::-1]; g['u']=u
    x0=np.flatnonzero(aj('a').any(1))[0]; til=np.zeros_like(g['a']); W_=til.shape[1]; c=5
    til[x0-2*c-4:x0-c-4,c:3*c+1]=1; til[x0-3*c-4+c:x0-2*c-4+c,:0]=0; til[x0-c-4:x0-4,0:c+1]=1; til[x0-c-4:x0-4,3*c:5*c]=1; til[x0-2*c-4:x0-c-4,5*c-1:6*c]=1
    g['ã']=g['a']|til; ce=g['c'].copy(); m=W_//2-2; ce[yb:yb+c,m:m+c]=1; ce[yb+c:yb+2*c-1,m-c:m]=1; g['ç']=ce
    e,é=G['e'][0],G['é'][0]; ac=é.copy(); ac[x0:]=0; i=g['i'].copy(); i[:x0-1]=0; r_=np.zeros((78,24),bool); q=np.flatnonzero(i.any(0)); ii=i[:,q[0]:q[-1]+1]; r_[:,8:8+ii.shape[1]]=ii; q=np.flatnonzero(ac.any(0)); aa=ac[:,q[0]:q[-1]+1]; r_[:,8:8+aa.shape[1]]|=aa[:,:16]; g['í']=r_
    k=np.zeros((78,H[1]),bool)
    def esc(t,x,p):
        for ch in t:
            if ch!=' ': a=g[ch]; o=x+(p-4-a.shape[1])//2; k[:,o:o+a.shape[1]]|=a
            x+=p
    esc('Comparando',26,35); esc('Comparação concluída',405,37); k[:,1148:1158]|=G['.'][0][:,:10]
    s=np.roll(k,5,0); s[:5]=0; s=nd.binary_dilation(s,structure=np.ones((1,3)))|nd.binary_dilation(k,structure=np.ones((1,3)))
    f=lambda v:nd.gaussian_filter(v.astype(float),.6); a=np.zeros((78,H[1],4)); fk,fs=f(k),f(s|k); a[...,:3]=VER[:3]+(INK[:3]-VER[:3])*fk[...,None]; a[...,3]=np.maximum(fk*INK[3],fs*VER[3])
    X=slice(22,1165); r[88:166,X]=a[:,X]; sal(n,r)
FM='../fontes/fzxbs_gb18030_apollozhcn.otf'
if __name__=='__main__':
    from PIL import ImageFont
    if 'banco' in sys.argv: KX,KY=ache(); banco()
    for c in('etc','match','comp2'):
        if c in sys.argv: globals()[c]()
    if 'ym' in sys.argv:
        n='ym_08'; o=en(n); r=np.zeros_like(o); F='../fontes/fot-modeminalargepro-m.otf'
        for i,(y0,y1,t,base,cap,wmax,cx) in enumerate(((0,182,'Inocente',122,92,440,243),(182,362,'Inocente',302,92,440,243),(362,541,'Culpado',488,100,390,251),(541,720,'Culpado',668,100,390,251))):
            e=o[(1 if i<2 else 3)*180+(2 if i<2 else 1):][:178]; 
            # tinta a partir da camada cheia
            y=(182,541)[i//2]; e=o[y:y+179]; ink=((e[...,:3].min(-1)>200)&(e[...,3]>200)); src=o[(0,182,362,541)[i]:][:179]
            q=nd.distance_transform_edt(~ink)-nd.distance_transform_edt(ink); xs=np.arange(-6,26); tab=np.array([np.median(src[(q>x-.5)&(q<=x+.5)],0) if ((q>x-.5)&(q<=x+.5)).sum()>5 else [np.nan]*4 for x in xs]); tab=np.stack([np.interp(xs,xs[np.isfinite(tab[:,0])],tab[np.isfinite(tab[:,0]),j]) for j in range(4)],1)
            f=ImageFont.truetype(F,800); im=Image.new('L',(8000,1400)); d=ImageDraw.Draw(im); d.text((100,1000),t,font=f,fill=255,anchor='ls',stroke_width=6); a=np.array(im); c=np.flatnonzero(a.any(0)); a=a[:,c[0]:c[-1]+1]; H=-f.getbbox('I',anchor='ls')[1]; z=cap/H; w=int(min(a.shape[1]*z,wmax)*4); h=int(1400*z*4); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)>127
            g=np.zeros((179*4,o.shape[1]*4),bool); by=int((base-(0,182,362,541)[i])*4-1000*z*4); g0=max(0,by); aa=a[max(0,-by):][:179*4-g0]; x0=int(cx*4-w/2); g[g0:g0+aa.shape[0],x0:x0+w]=aa
            q=(nd.distance_transform_edt(~g)-nd.distance_transform_edt(g))/4; v=np.stack([np.interp(q,xs,tab[:,j]) for j in range(4)],-1); al=v[...,3:]; pm=cv2.resize(v[...,:3]*al,(o.shape[1],179),interpolation=cv2.INTER_AREA); al=cv2.resize(al[...,0],(o.shape[1],179),interpolation=cv2.INTER_AREA)[...,None]
            Y=(0,182,362,541)[i]; r[Y:Y+179]=np.concatenate([pm/np.maximum(al,1e-3),al],-1)
        sal(n,r)
