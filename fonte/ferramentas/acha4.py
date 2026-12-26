import sys; from cen4c import *
t=sys.argv[1]; d=en(t); s=cv2.SIFT_create(1500); g=lambda a:cv2.resize(lum(a).astype('uint8'),None,fx=.5,fy=.5); kb,db=s.detectAndCompute(g(d),None); R=[]
import re
C=sorted({re.search(r'__(bg00\w\w)_iml',f.name).group(1) for f in SAI.glob('*02_dtcbg__bg00*')})
for c in C:
    ka,da=s.detectAndCompute(g(en(c)),None); m=[p for p,q in cv2.BFMatcher().knnMatch(da,db,k=2) if p.distance<.7*q.distance]; R.append((len(m),c))
print(t,sorted(R)[::-1][:3],len(C))
