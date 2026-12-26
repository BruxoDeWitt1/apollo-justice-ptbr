# embute a logo no index.html (assim a pagina continua sendo um arquivo so).  uso: python pagina_logo.py logo.webp
import sys,re,io,base64
from pathlib import Path
from PIL import Image
P=Path(__file__).resolve().parent.parent/'distribuicao/pagina/index.html'
im=Image.open(sys.argv[1]).convert('RGBA'); a=im.getchannel('A'); print('original',im.size,'alfa',a.getextrema())
im=im.crop(a.point(lambda v:255 if v>8 else 0).getbbox()); print('recorte',im.size)
def uri(lado,fmt,**k):
    c=im.copy(); c.thumbnail((lado,lado),Image.LANCZOS); b=io.BytesIO(); c.save(b,fmt,**k); print(fmt,c.size,len(b.getvalue())); return c.size,f'data:image/{fmt.lower()};base64,'+base64.b64encode(b.getvalue()).decode()
t=P.read_text('utf-8')
(w,h),u=uri(900,'WEBP',quality=86); _,ico=uri(64,'PNG',optimize=True)
img=f'<img class="logo" src="{u}" width="{w}" height="{h}" alt="Logo de Bruxo DeWitt">'
t,n=re.subn(r'<svg viewBox.*?</svg>|<img class="logo"[^>]*>',lambda m:img,t,count=1,flags=re.S); assert n==1
t=re.sub(r'<link rel="icon"[^>]*>\n','',t).replace('<link rel="preconnect"',f'<link rel="icon" href="{ico}">\n<link rel="preconnect"',1)
P.write_text(t,'utf-8',newline='\n')
