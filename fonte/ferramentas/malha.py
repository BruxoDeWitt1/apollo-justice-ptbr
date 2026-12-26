# le/edita .mesh (RE Engine) das placas 3D: posicoes, normais, uv, ossos, indices
import struct,numpy as np
from pathlib import Path
B=Path(__file__).resolve().parent.parent
def arq(n,raiz='original'): return B/raiz/f'natives/stm/art/gs6/obj/etc/{n}/model/{n}.mesh.230612127.en'
class Malha:
    def __init__(s,f):
        s.b=bytearray(open(f,'rb').read()); b=s.b; U=lambda o:struct.unpack_from('<Q',b,o)[0]; I=lambda o:struct.unpack_from('<I',b,o)[0]
        lod,buf,nomes=U(32),U(72),U(136); s.lod=lod; s.nlod,s.nmat=b[lod],b[lod+1]; el,vb=U(buf),U(buf+8); s.vtam,s.itam_=I(buf+24),I(buf+28); s.ini=vb; ib=vb+s.itam_; s.ib=ib
        s.el=[struct.unpack_from('<HHI',b,el+8*i) for i in range(struct.unpack_from('<H',b,buf+32)[0])]
        s.mats=[]; no=nomes
        for i in range(s.nmat): o=U(no+8*i); s.mats.append(bytes(b[o:b.index(0,o)]).decode())
        L=U(lod+64); s.grupos=[]; ng=b[L]; go=U(L+8)
        for g in range(ng):
            o=U(go+8*g); ns=b[o+1]; s.grupos.append((o,I(o+8),I(o+12),[(o+16+24*k,)+struct.unpack_from('<4I',b,o+16+24*k) for k in range(ns)]))
        s.nv=(s.el[1][2]-s.el[0][2])//s.el[0][1]; s.V={}
        for t,st,of in s.el: s.V[t]=np.frombuffer(b,np.uint8,s.nv*st,vb+of).reshape(s.nv,st)
        s.pos=s.V[0].copy().view('<f4').reshape(-1,3); s.nor=s.V[1].copy().view('i1'); s.uv=s.V[2].copy().view('<f2').astype(float); s.pes=s.V[4]; s.idx=np.frombuffer(b,'<u2',(s.vtam-s.itam_)//2,ib)
if __name__=='__main__':
    import sys
    for n in sys.argv[1:]:
        m=Malha(arq(n)); print(n,'nv',m.nv,'mats',m.mats,'el',m.el,'lods',m.nlod)
        for o,vc,ic,sm in m.grupos:
            print(' grupo v',vc,'i',ic)
            for (e,mat,c,fs,vs) in sm:
                ix=m.idx[fs:fs+c].astype(int)+vs; u=np.unique(ix); p=m.pos[u]; os_,ct=np.unique(m.pes[u][:,:8],axis=0,return_counts=True); print('  ',m.mats[mat&255],hex(mat),'c',c,'v',vs,len(u),'min',p.min(0).round(3),'max',p.max(0).round(3),'uv',m.uv[u].min(0).round(2),m.uv[u].max(0).round(2),'ossos',len(os_),os_[0][:4])
