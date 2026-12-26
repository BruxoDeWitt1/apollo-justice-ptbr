import sys,glob,os; from PIL import Image,ImageDraw
o,W,n,pad=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; ims=[]
for f in sorted(sum([glob.glob('../ref_nomes/lang/'+p) for p in pad.split(',')],[])):
    im=Image.open(f).convert('RGBA'); im=im.resize((W,int(im.height*W/im.width))); b=Image.new('RGB',im.size,(90,90,120)); b.paste(im,(0,0),im); ImageDraw.Draw(b).text((3,3),os.path.basename(f),fill=(255,0,0)); ims.append(b)
h=max(i.height for i in ims); s=Image.new('RGB',(W*n,h*((len(ims)+n-1)//n)))
for i,m in enumerate(ims): s.paste(m,(i%n*W,i//n*h))
s.save(o); print(s.size)
