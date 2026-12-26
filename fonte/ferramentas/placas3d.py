# placas 3D do tribunal com letras em portugues (malhas novas no formato original)
from malha import *; import shapely,mapbox_earcut as ec
from shapely.geometry import Polygon,MultiPolygon; from shapely.affinity import affine_transform as AF
from shapely.ops import unary_union
from fontTools.ttLib import TTFont; from fontTools.pens.recordingPen import DecomposingRecordingPen
W='C:/Windows/Fonts/'
def glifo(ft,ch,n=5):
    gs=ft.getGlyphSet(); g=ft.getBestCmap()[ord(ch)]; p=DecomposingRecordingPen(gs); gs[g].draw(p); C=[];c=[]
    for op,a in p.value:
        if op=='moveTo': c=[a[0]]
        elif op=='lineTo': c.append(a[0])
        elif op in('qCurveTo','curveTo'):
            if op=='curveTo': segs=[(c[-1],)+tuple(a)]
            else:
                a=list(a)
                if a[-1] is None:
                    a=a[:-1]; s=((a[-1][0]+a[0][0])/2,(a[-1][1]+a[0][1])/2); c=[s]; a.append(s)
                segs=[];o=c[-1]
                for i,q in enumerate(a[:-1]): e=a[-1] if i==len(a)-2 else ((q[0]+a[i+1][0])/2,(q[1]+a[i+1][1])/2); segs.append((o,q,e)); o=e
            for s in segs:
                for t in np.linspace(0,1,n+1)[1:]:
                    P_=[np.array(v,float) for v in s]
                    while len(P_)>1: P_=[x*(1-t)+y*t for x,y in zip(P_,P_[1:])]
                    c.append(tuple(P_[0]))
        elif op in('closePath','endPath'):
            if len(c)>2: C.append(c)
            c=[]
    r=Polygon()
    ar=lambda c:sum(x0*y1-x1*y0 for (x0,y0),(x1,y1) in zip(c,c[1:]+c[:1]))/2
    C=sorted(C,key=lambda c:-abs(ar(c))); s0=np.sign(ar(C[0])) if C else 1
    for c in C: q=Polygon(c).buffer(0); r=r.union(q) if np.sign(ar(c))==s0 else r.difference(q)
    return r,ft['hmtx'][g][0]
def palavra(fonte,t,esp=0,gordo=0):
    """lista (poligono,letra) na escala da fonte; altura da maiuscula = 1"""
    ft=TTFont(W+fonte); H=glifo(ft,'H')[0].bounds; k=1/(H[3]-H[1]); x=0; R=[]
    for ch in t:
        g,a=glifo(ft,ch); 
        if ch!=' ': g=AF(g,[k,0,0,k,x*k,0]); R.append((g.buffer(gordo) if gordo else g,ch))
        x+=a+esp*(H[3]-H[1])
    return R
def encaixa(R,x0,x1,base,cap,maxcond=1.0):
    """centra em x0..x1 com maiuscula de altura cap; aperta/abre na largura ate caber"""
    a=min(g.bounds[0] for g,_ in R); b=max(g.bounds[2] for g,_ in R); kx=min(cap*maxcond,(x1-x0)/(b-a)); o=(x0+x1)/2-kx*(a+b)/2; return [AF(g,[kx,0,0,cap,o,base]) for g,_ in R]
def polis(g): g=shapely.set_precision(g,1e-5).simplify(1.6e-4); return [p for p in (g.geoms if hasattr(g,'geoms') else [g]) if p.geom_type=='Polygon' and p.area>1e-8]
class Peca:
    def __init__(s): s.p=[];s.n=[];s.uv=[];s.o=[];s.i=[];s.q=0
    def poe(s,p,n,uv,o,i): p=np.asarray(p,float); k=len(p); s.p.append(p); s.n.append(np.broadcast_to(n,(k,3))); s.uv.append(np.asarray(uv(p) if callable(uv) else np.broadcast_to(uv,(k,2)),float)); s.o+= [o]*k; s.i.append(np.asarray(i).reshape(-1)+s.q); s.q+=k
    def chapa(s,g,z,uv,o,frente=True):
        for p in polis(g):
            p=shapely.geometry.polygon.orient(p); rs=[np.array(r.coords)[:-1] for r in [p.exterior,*p.interiors]]; v=np.concatenate(rs); t=ec.triangulate_float64(v,np.cumsum([len(r) for r in rs]).astype(np.uint32)).reshape(-1,3).astype(int); A=v[t]; cr=np.cross(np.c_[A[:,1]-A[:,0],np.zeros(len(t))],np.c_[A[:,2]-A[:,0],np.zeros(len(t))])[:,2]; inv=(cr>0)!=frente; t[inv]=t[inv][:,::-1]; s.poe(np.c_[v,np.full(len(v),z)],(0,0,1 if frente else -1),uv,o,t)
    def lado(s,g,z0,z1,uv,o,dentro=False):
        for p in polis(g):
            p=shapely.geometry.polygon.orient(p)
            for r in [p.exterior,*p.interiors]:
                c=np.array(r.coords)[:-1]; n=len(c); d=np.roll(c,-1,0)-c; nr=np.c_[d[:,1],-d[:,0]]; nr/=np.maximum(np.linalg.norm(nr,axis=1),1e-12)[:,None]; an=np.roll(nr,1,0); V=[];N=[];I=[]
                for j in range(n):
                    k=(j+1)%n; b=len(V); suave=lambda q,m,w: (m+w)/max(np.linalg.norm(m+w),1e-9) if m@w>.6 else q
                    n0,n1=suave(nr[j],nr[j],an[j]),suave(nr[j],nr[j],nr[k])
                    V+=[(*c[j],z0),(*c[k],z0),(*c[k],z1),(*c[j],z1)]; N+=[(*n0,0),(*n1,0),(*n1,0),(*n0,0)]; q=[b,b+1,b+2,b,b+2,b+3]; I+=q[::-1] if dentro else q
                N=np.array(N)*(-1 if dentro else 1); s.poe(V,N,uv,o,I)
def regras(m,sub,lim=.3):
    """uv afim (frente, lado) aprendida da malha original"""
    e,mat,c,fs,vs=sub; t=(m.idx[fs:fs+c].astype(int)+vs).reshape(-1,3); T=m.pos[t]; f=np.cross(T[:,1]-T[:,0],T[:,2]-T[:,0]); f/=np.maximum(np.linalg.norm(f,axis=1),1e-12)[:,None]; R=[]
    for k in (f[:,2]>.9,abs(f[:,2])<lim):
        if k.sum()<5: R.append(None); continue
        u=np.unique(t[k]); A=np.c_[m.pos[u][:,:2],np.ones(len(u))]; M=np.linalg.lstsq(A,m.uv[u],rcond=None)[0]; lo,hi=m.uv[u].min(0),m.uv[u].max(0); med=np.median(m.uv[u],0); er=np.std(A@M-m.uv[u],0); R.append((lambda p,M=M,lo=lo,hi=hi,med=med,er=er: np.where(er<.01,np.clip(np.c_[p[:,:2],np.ones(len(p))]@M,lo,hi),med)))
    return R
def grava(m,pecas,saida):
    """pecas: na ordem dos submodelos de m"""
    b=bytearray(m.b[:m.ini]); subs=[(g,s_) for g in m.grupos for s_ in g[3]]; assert len(subs)==len(pecas); dom=m.pes; nv=ni=0; P_=[];N=[];UV=[];PE=[];IX=[];tot={}
    orig={}
    for i in range(m.nv): orig.setdefault(int(m.pes[i][0]) if m.pes[i][8]==255 else None,i)
    for (g,(e,mat,c,fs,vs)),pc in zip(subs,pecas):
        p=np.concatenate(pc.p); n=np.concatenate(pc.n); ix=np.concatenate(pc.i); assert len(p)<65536 and ix.max()<len(p); struct.pack_into('<3I',b,e+4,len(ix),ni,nv); P_.append(p);N.append(n);UV.append(np.concatenate(pc.uv)); PE.append(m.pes[[orig[o] for o in pc.o]]); IX.append(ix); r=len(ix)
        if r%2: IX.append([0]); r+=1
        t=tot.setdefault(g[0],[0,0]); t[0]+=len(p); t[1]+=r; nv+=len(p); ni+=r
    for o,(v,i) in tot.items(): struct.pack_into('<II',b,o+8,v,i)
    P_,N,UV,PE,IX=map(np.concatenate,(P_,N,UV,PE,IX)); z=np.abs(N[:,2])>.9; tg=np.where(z[:,None],np.array([1.,0,0]),np.c_[-N[:,1],N[:,0],np.zeros(nv)]); tg/=np.maximum(np.linalg.norm(tg,axis=1),1e-9)[:,None]; q=np.zeros((nv,8),'i1'); q[:,:3]=np.round(N*127); q[:,4:7]=np.round(tg*127); q[:,7]=-128
    D={0:P_.astype('<f4').tobytes(),1:q.tobytes(),2:UV.astype('<f2').tobytes(),3:UV.astype('<f2').tobytes(),4:PE.tobytes(),5:b'\xff'*4*nv}; el=struct.unpack_from('<Q',m.b,struct.unpack_from('<Q',m.b,72)[0])[0]; buf=struct.unpack_from('<Q',m.b,72)[0]; v=b''
    for i,(t,st,of) in enumerate(m.el): struct.pack_into('<I',b,el+8*i+4,len(v)); assert len(D[t])==st*nv; v+=D[t]
    vt=len(v); assert vt%4==0
    if vt%16: v+=b'\0'*(16-vt%16)
    vt=len(v); idx=IX.astype('<u2').tobytes(); fim=vt+len(idx); tt=-(-fim//16)*16; struct.pack_into('<II',b,buf+24,tt,vt); struct.pack_into('<II',b,buf+36,fim,fim); b+=v+idx+b'\0'*(tt-fim); struct.pack_into('<I',b,8,len(b)); saida.parent.mkdir(parents=True,exist_ok=True); saida.write_bytes(bytes(b)); print(saida.name,'v',nv,'i',ni,len(b))
def duas(n,l1,l2,mat,bd,fonte='arialbd.ttf',gordo=.02):
    """placas de duas linhas: letra (frente+lado) e contorno unico atras"""
    m=Malha(arq(n)); S_={m.mats[s_[1]&255]:s_ for s_ in m.grupos[0][3]}; P_={k:Peca() for k in S_}; zt=lambda k:(lambda z:(z.min(),z.max()))(m.pos[np.unique(m.idx[S_[k][3]:S_[k][3]+S_[k][2]].astype(int)+S_[k][4])][:,2])
    for o,(ln,k) in enumerate(((l1,mat[0]),(l2,mat[1]))):
        if ln is None: P_[k].poe([(0,1.15,1.62)]*3,(0,0,1),(0,0),o,[0,1,2]); continue
        t,x0,x1,base,cap=ln; G=encaixa(palavra(fonte,t,gordo=gordo),x0,x1,base,cap,1.05); rf,rl=regras(m,S_[k]); z0,z1=zt(k); yo=m.pos[np.unique(m.idx[S_[k][3]:S_[k][3]+S_[k][2]].astype(int)+S_[k][4])][:,1]; mv=lambda f:(lambda p:f(np.c_[p[:,0],yo.min()+(p[:,1]-base)/cap*(np.ptp(yo)),p[:,2]])); rf,rl=mv(rf),mv(rl)
        for g in G: P_[k].chapa(g,z1,rf,o); P_[k].lado(g,z0,z1,rl,o)
        u=unary_union([g.buffer(.0095,quad_segs=4) for g in G]); u=u.buffer(.004).buffer(-.004); u=unary_union([Polygon(p.exterior,[r for r in p.interiors if Polygon(r).area>2e-5]) for p in polis(u)]); z0,z1=zt(bd[1]); P_[bd[0]].chapa(u,z1,regras(m,S_[bd[0]])[0],o); P_[bd[1]].lado(u,z0,z1,regras(m,S_[bd[1]])[1],o)
    grava(m,[P_[m.mats[s_[1]&255]] for s_ in m.grupos[0][3]],arq(n,'mod'))
def letra_a_letra(n,t,donos,x0,x1,base,cap,contorno,fonte='BOD_B.TTF',gordo=.015,esp=0,maxcond=1.15,saida=True):
    """veredictos: cada letra presa ao osso donos[i]; submodelos de contorno identificados por contorno(z0,mat)"""
    m=Malha(arq(n)); G=encaixa(palavra(fonte,t,gordo=gordo,esp=esp),x0,x1,base,cap,maxcond); pc=[]
    for g_ in m.grupos:
        for s_ in g_[3]:
            u=np.unique(m.idx[s_[3]:s_[3]+s_[2]].astype(int)+s_[4]); os_=set(m.pes[u][:,0].tolist()); z=m.pos[u][:,2]; rf,rl=regras(m,s_); k=Peca(); eh=contorno(m.mats[s_[1]&255],z.min())
            for g,o in zip(G,donos):
                if o not in os_: continue
                h=g.buffer(.0095,quad_segs=4) if eh else g; k.chapa(h,z.max(),rf,o); k.lado(h,z.min(),z.max(),rl,o)
            if not k.p: k.poe([(0,1.15,1.62)]*3,(0,0,1),(0,0),min(os_),[0,1,2])
            pc.append(k)
    grava(m,pc,arq(n,'mod'))
def khurain(n,t,donos,x0,x1,base,cap,linhas,esc_,fonte='OLDENGL.TTF',gordo=.026):
    """veredicto de Khura'in: malha + atlas pintado. linhas: (letras i0..i1, x px, base px)"""
    from docs6 import carrega,sg,poli,nd
    tx={'etc016':'gs6_etc016_y_bm_hq_nomip_eng','etc017':'gs6_etc017_m_bm_hq_nomip_eng'}[n]; m=Malha(arq(n)); G=encaixa(palavra(fonte,t,gordo=gordo,esp=.055),x0,x1,base,cap,1.2); a=carrega(tx); H_,L_=a.shape[:2]; o=a.copy(); K=4
    from PIL import Image,ImageDraw
    pos_={}; M=np.zeros((H_*K,L_*K),bool)
    for i0,i1,X,Y in linhas:
        g0=G[i0].bounds[0]
        for i in range(i0,i1): pos_[i]=(X-g0*esc_,Y+base*esc_)
    def px(i,p): p=np.asarray(p); X,Y=pos_[i]; return np.c_[X+p[:,0]*esc_,Y-p[:,1]*esc_]
    im=Image.new('L',(L_*K,H_*K)); d=ImageDraw.Draw(im)
    for i,g in enumerate(G):
        for p in polis(g):
            d.polygon([tuple(v) for v in px(i,p.exterior.coords)*K],fill=255)
            for r in p.interiors: d.polygon([tuple(v) for v in px(i,r.coords)*K],fill=0)
    M=np.array(im)>127; ds=(nd.distance_transform_edt(M)-nd.distance_transform_edt(~M))/K; ds=ds.reshape(H_,K,L_,K).mean((1,3)); c3=o[...,:3]; mx,mn=c3.max(-1),c3.min(-1)
    if n=='etc016': dentro=(c3[...,2]>c3[...,1]*1.5)&(c3[...,2]>55); dentro=nd.binary_erosion(dentro,iterations=3); ix=nd.distance_transform_edt(~dentro,return_distances=False,return_indices=True); fill=c3[ix[0],ix[1]]; fill=np.where(dentro[...,None],fill,nd.gaussian_filter(fill,(2,2,0))); ouro=(214,178,104); fb=np.ones(ds.shape)
    else:
        jan=c3[10:180,20:180]; w=(jan.min(-1)>90)|((jan[...,0]>200)&(jan[...,1]>80)); w=nd.binary_erosion(w,iterations=3); perf=np.array([np.median(jan[y][w[y]],0) if w[y].sum()>3 else [np.nan]*3 for y in range(170)]); ok=~np.isnan(perf[:,0]); perf=np.stack([np.interp(np.arange(170),np.flatnonzero(ok),perf[ok,j]) for j in range(3)],-1); perf=nd.gaussian_filter1d(perf,3,axis=0); fill=np.zeros_like(c3)
        for i0,i1,X,Y in linhas:
            top=Y-cap*esc_*1.05; ys=np.arange(H_); fr=np.clip((ys-top)/(Y+4-top),0,1)*169; f=np.stack([np.interp(fr,np.arange(170),perf[:,j]) for j in range(3)],-1); q=(ys>top-25)&(ys<Y+45); fill[q]=f[q][:,None]
        ouro=(196,160,104); fb=np.ones(ds.shape)
    bev=np.clip((ds-3)/5,0,1); sombra=.75+.4*bev if n=='etc016' else .86+.14*bev; gl=np.clip(1-(-ds-1)/9,0,1)*.6 if n=='etc017' else 0*ds
    ne=np.zeros_like(c3)+np.array([26,14,14])*gl[...,None]; al=lambda v:np.clip(v+.5,0,1)[...,None]; ne=ne*(1-al(ds+1.2))+np.array([40,28,18])*al(ds+1.2); ne=ne*(1-al(ds))+np.array(ouro)*al(ds); ne=ne*(1-al(ds-2.8))+fill*sombra[...,None]*al(ds-2.8); a[...,:3]=ne; sg(tx,a)
    pc=[]
    for g_ in m.grupos:
        for s_ in g_[3]:
            u=np.unique(m.idx[s_[3]:s_[3]+s_[2]].astype(int)+s_[4]); os_=set(m.pes[u][:,0].tolist()); z=m.pos[u][:,2]; k=Peca(); T=m.pos[m.idx[s_[3]:s_[3]+s_[2]].astype(int)+s_[4]].reshape(-1,3,3); casco=z.max()>1.662; uz=(2.5/512,2.5/512)
            for i,(g,o_) in enumerate(zip(G,donos)):
                if o_ not in os_: continue
                h=g.buffer(.0045,quad_segs=3); 
                if casco: h=g.buffer(.0115,quad_segs=3); k.chapa(h,z.max(),uz,o_,False); k.chapa(h,z.min(),uz,o_,True); k.lado(h,z.min(),z.max(),uz,o_,True)
                else: k.chapa(h,z.max(),lambda p,i=i:px(i,p[:,:2])/[L_,H_],o_); k.chapa(h,z.min(),uz,o_,False); k.lado(h,z.min(),z.max(),uz,o_)
            pc.append(k)
    grava(m,pc,arq(n,'mod'))
if __name__=='__main__':
    duas('etc001',('Depoimento',-.44,.47,1.205,.135),('da Testemunha',-.45,.475,.99,.135),('onR__base','onR__wit'),('onR__white','onR__tes'))
    duas('etc002',('Acareação',-.41,.50,1.075,.2),None,('onR__WHITE','onR__exam'),('onR__cros','onR__base'))
    duas('etc011',('Desbloqueio',-.46,.48,1.205,.13),('Concluído',-.46,.48,.995,.13),('onR__Succ','onR__base'),('onR__WHITE','onR__Unlok'),fonte='arialbi.ttf')
    letra_a_letra('etc003','Culpado',(0,1,2,3,4,5,5),-.425,.43,1.08,.185,lambda mt,z:mt.endswith('VA00'))
    letra_a_letra('etc004','Inocente',(0,1,2,3,4,5,6,7),-.62,.64,1.06,.215,lambda mt,z:z<1.612)
    khurain('etc016','Culpado',(0,1,2,3,4,5,5),-.43,.415,1.055,.23,((0,3,18,236),(3,7,18,440)),920)
    khurain('etc017','Inocente',(0,0,0,1,1,1,1,1),-.65,.62,1.06,.24,((0,3,24,220),(3,8,16,450)),640)
