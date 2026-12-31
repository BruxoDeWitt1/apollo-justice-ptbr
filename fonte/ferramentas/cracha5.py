# AA5: identificacao do detetive Brilhante (textura "_eng_" do modelo, sem sufixo .en) em portugues. uso: cracha5.py <previa>
# originais: extrair_nomes.py 'neck_hair_bm_nomip_eng' x
import sys,numpy as np
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as N
B=Path(__file__).resolve().parent.parent; F='C:/Windows/Fonts/'
def limpa(a,cx,m):
    """apaga os pixels da mascara m dentro da caixa, difundindo o fundo em volta"""
    x0,y0,x1,y1=cx; r=a[y0:y1,x0:x1]; s=m[y0:y1,x0:x1]; i=N.distance_transform_edt(s,return_distances=False,return_indices=True); r[s]=r[i[0][s],i[1][s]]
    for _ in range(60):
        g=np.stack([N.uniform_filter(r[...,k],3,mode='nearest') for k in range(4)],-1); r[s]=g[s]
def texto(a,t,fonte,x0,x1,y0,y1,cor,var=None,z=12,ref=None):
    """escreve t entre x0..x1 (largura) e y0..y1 (altura da letra ref)"""
    f=ImageFont.truetype(F+fonte,400)
    if var: f.set_variation_by_axes(var)
    b=f.getbbox(t); im=Image.new('L',(b[2]+40,700)); ImageDraw.Draw(im).text((20,100),t,font=f,fill=255); rb=f.getbbox(ref or t[0]); c=np.array(im)
    xs=np.flatnonzero(c.any(0)); im=im.crop((xs[0],0,xs[-1]+1,700)); fx=(x1-x0)*z/im.width; fy=(y1-y0)*z/(rb[3]-rb[1])
    im=im.resize((round(im.width*fx),round(700*fy)),Image.LANCZOS); H,W=a.shape[:2]; q=Image.new('L',(220*z,170*z)); ox,oy=int(x0)-4,int(y0)-20
    q.paste(im,(round((x0-ox)*z),round((y0-oy)*z-(100+rb[1])*fy))); q=np.array(q.resize((220,170),Image.BOX))/255.
    r=a[oy:oy+170,ox:ox+220]; k=q[:r.shape[0],:r.shape[1],None]; r[...,:3]=r[...,:3]*(1-k)+np.array(cor)*k
def faz(c):
    n=f'art__gs5__obj__chr__{c}__model__textures__gs5_{c}_neck_hair_bm_nomip_eng_iml4.png'; o=np.array(Image.open(B/'ref_nomes/png'/n).convert('RGBA')).astype(float); a=o.copy(); L=o[...,:3].mean(-1)
    m=np.zeros(L.shape,bool); cx=(541,18,742,37); s=np.s_[cx[1]:cx[3],cx[0]:cx[2]]; m[s]=o[s][...,0]>112; m=N.binary_dilation(m,np.ones((3,3))); m[:cx[1]]=0; m[cx[3]:]=0; limpa(a,(536,17,744,37),m)
    m=np.zeros(L.shape,bool)
    for x0,y0,x1,y1 in((627,48,744,79),(627,83,714,112)):
        s=np.s_[y0:y1,x0:x1]; m[s]=L[s]<N.percentile_filter(L,85,size=(9,9))[s]-7
    m=N.binary_dilation(m,np.ones((3,3))); m[:,:626]=0; limpa(a,(625,46,744,114),m)
    esc=(62,62,62)
    texto(a,'Departamento de Polícia','bahnschrift.ttf',539,741,21.2,33.8,(252,246,226),var=[600,100],ref='D')
    texto(a,'Nome','timesbd.ttf',629.3,641.5,50.3,54,(90,90,90)); texto(a,'Cargo','timesbd.ttf',629.3,642.5,85.3,89,(90,90,90))
    texto(a,'Bobby Brilhante',SERIF,629,742,58,74.6,esc,ref='B'); texto(a,'Detetive',SERIF,629,703,93,109,esc,ref='D')
    a[...,3]=o[...,3]; d=np.abs(a-o).max(-1)>0; ys,xs=np.nonzero(d); print(c,'mudou x',xs.min(),xs.max(),'y',ys.min(),ys.max())
    im=Image.fromarray(a.round().clip(0,255).astype('uint8')); im.save(B/'traducao/imagens/nomes'/n); return im
SERIF='BOD_CR.TTF' if Path(F+'BOD_CR.TTF').exists() else 'times.ttf'
if __name__=='__main__':
    I=[faz(c) for c in('chr108','chr130')]; I[0].crop((515,10,765,170)).convert('RGB').resize((1500,960),Image.LANCZOS).save(sys.argv[1]+'/cr2.png')
