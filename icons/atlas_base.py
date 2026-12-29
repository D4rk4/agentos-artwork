"""Atlas 16. Integer pixels, no alpha blending. Coordinates refer to a 32-unit design grid."""
from functools import lru_cache
import math
PAL='000000 800000 008000 808000 000080 800080 008080 c0c0c0 808080 ff0000 00ff00 ffff00 0000ff ff00ff 00ffff ffffff'.split()
K,M,G,O,N,P,T,S,D,R,L,Y,B,F,C,W,X=range(17)
# black, maroon, green, olive, navy, purple, teal, silver, dark gray,
# red, lime, yellow, blue, fuchsia, cyan, white, transparent
letters=dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789?!+->/',[
'25755','65656','34443','65556','74647','74644','34553','55755','72227','11152','55655','44447','57755','57555','25552','65644','25573','65655','34216','72222','55557','55552','55775','55255','55222','71247',
'75557','26227','71247','71217','55711','74617','34757','71122','75757','75716','61202','22202','02720','00700','42124','11244']))
class Canvas:
 def __init__(self,n):
  self.n=n;self.d=bytearray([X])*(n*n);self.small=n<24;self.fine=n>=40
 def pt(self,x):return min(self.n-1,max(0,int((x+.5)*self.n/32)))
 def span(self,x,y,r,b,c):
  x=max(x,0);r=min(r,self.n-1)
  if r<x:return
  row=bytes([c])*(r-x+1)
  for z in range(max(y,0)*self.n,min(b+1,self.n)*self.n,self.n):self.d[z+x:z+r+1]=row
 def box(self,x,y,r,b,c,edge=None):
  x,y,r,b=map(self.pt,(x,y,r,b))
  if edge!=None:
   self.span(x,y,r,b,edge)
   e=max(1,self.n//38)
   if r-x>e and b-y>e:self.span(x+e,y+e,r-e,b-e,c)
  else:self.span(x,y,r,b,c)
 def line(self,c,*xy,w=1):
  a,b,*rest=map(self.pt,xy)
  z=max(1,round(self.n*w/32));u=z//2;v=z-u-1
  for x,y in zip(rest[::2],rest[1::2]):
   if a==x or b==y:self.span(min(a,x)-u,min(b,y)-u,max(a,x)+v,max(b,y)+v,c)
   else:
    t=max(abs(a-x),abs(b-y))
    for j in range(t+1):
     h=a+round((x-a)*j/t);k=b+round((y-b)*j/t)
     self.span(h-u,k-u,h+v,k+v,c)
   a,b=x,y
 def poly(self,c,*xy,e=K):
  ps=list(zip(map(self.pt,xy[::2]),map(self.pt,xy[1::2])))
  for y in range(min(p[1] for p in ps),max(p[1] for p in ps)+1):
   xs=sorted(a+(y-b)*(x-a)/(d-b) for (a,b),(x,d) in zip(ps,ps[1:]+ps[:1]) if min(b,d)<=y<max(b,d))
   for lo,hi in zip(xs[::2],xs[1::2]):self.span(round(lo),y,round(hi),y,c)
  self.line(c if e is None else e,*xy,*xy[:2])
 def oval(self,x,y,r,b,c,e=K):
  x,y,r,b=map(self.pt,(x,y,r,b));cx=(x+r)/2;cy=(y+b)/2
  for inset,col in [(0,e),(max(1,self.n//38) if e!=None else 0,c)]:
   if col==None:continue
   rx=(r-x+1)/2-inset;ry=(b-y+1)/2-inset
   if rx<=0 or ry<=0:continue
   for v in range(y+inset,b-inset+1):
    h=rx*math.sqrt(max(0,1-((v-cy)/ry)**2))
    self.span(math.ceil(cx-h),v,math.floor(cx+h),v,col)
 def bevel(self,x,y,r,b,c=S,hi=W,lo=D):
  self.box(x,y,r,b,c,K)
  if self.pt(r)-self.pt(x)>=5 and self.pt(b)-self.pt(y)>=4:
   t=max(1,round(28/self.n))
   self.line(lo,x+t,b-t,r-t,b-t,r-t,y+t)
   self.line(hi,x+t,b-2*t,x+t,y+t,r-t,y+t)
   if self.n>=64:self.line(c,x+2,y+2,r-2,y+2)
 def label(self,st,c,x,y,w,h):
  m=len(st)*4-1;cw=max(1,(self.pt(x+w-1)-self.pt(x)+1)//m);ch=max(1,(self.pt(y+h-1)-self.pt(y)+1)//5)
  a=(self.pt(x)+self.pt(x+w-1)+1-m*cw)//2;b=(self.pt(y)+self.pt(y+h-1)+1-5*ch)//2
  for t in st:
   for j,row in enumerate(letters[t]):
    for i in range(3):
     if int(row)&(4>>i):self.span(a+i*cw,b+j*ch,a+(i+1)*cw-1,b+(j+1)*ch-1,c)
   a+=cw*4
 def stamp(self,name,x=14,y=14,w=18,rim=True):
  a=self.pt(x);b=self.pt(y);size=min(self.n-a,self.n-b,max(5,round(w*self.n/32)))
  data=draw(name,size)
  for border in ([True,False] if rim else [False]):
   for j,c in enumerate(data):
    if c==X:continue
    u=a+j%size;v=b+j//size
    if border:self.span(u-1,v-1,u+1,v+1,W)
    else:self.d[v*self.n+u]=c
 def paper(self,x=5,y=1,r=26,b=30,color=W):
  p=self.poly;l=self.line
  p(color,x,y,r-7,y,r,y+7,r,b,x,b)
  if not self.small:l(D,x+1,b-1,r-1,b-1,r-1,y+8)
  p(S,r-7,y,r-7,y+7,r,y+7)
  if self.fine:l(S,x+2,y+2,x+2,b-2)
 def screen(self,term=False):
  p=self.poly;l=self.line;q=self.box
  p(D,7,24,24,24,28,29,4,29)
  q(10,21,21,26,S,K);l(W,6,28,25,28)
  self.bevel(1,3,30,23)
  q(4,6,27,19,K if term else N,K)
  if not term:
   p(T,6,17,14,10,19,14,25,8,26,8,26,18,6,18,e=None)
   l(C,6,17,14,10,18,13,25,7)
   if not self.small:q(8,8,10,10,Y)
  else:
   l(C,7,9,11,12,7,15,w=2);q(14,15,20,16,W)
  if not self.small:q(23,21,26,21,G);q(25,21,26,21,L)
 def window(self):
  self.bevel(1,3,30,28)
  self.box(3,5,28,10,N);self.box(4,6,7,8,C);self.box(25,6,27,8,W)
  self.box(3,12,28,26,W,D)
 def book(self,color=T):
  self.bevel(4,2,27,29,color,C,N);self.box(7,25,26,28,W,K)
  self.line(N,9,4,9,24)
  if not self.small:self.line(W,10,4,10,23)
 def folder(self,opened=False):
  p=self.poly;l=self.line;q=self.box
  p(O,1,6,3,4,13,4,16,7,28,7,29,8,29,26,1,26)
  l(Y,2,9,2,6,4,5,12,5,15,8,27,8)
  if opened:
   p(W,4,9,26,9,26,21,4,21)
   p(Y,1,27,5,13,31,13,27,27)
   l(W,3,24,6,14,29,14);l(O,4,26,26,26,29,16)
  else:
   p(Y,1,10,29,10,30,11,30,26,29,27,2,27,1,26)
   l(W,2,24,2,11,28,11);l(O,3,26,29,26,29,12)
   if self.n>=24:q(5,14,13,16,W,O)
   if self.fine:l(O,22,23,26,19,26,20,23,23)
 def head(self,x,y,c):
  self.poly(c,x,y+19,x,y+13,x+4,y+9,x+11,y+9,x+15,y+13,x+15,y+19)
  self.oval(x+3,y,x+12,y+10,Y)
  self.line(M,x+4,y+4,x+7,y+1,x+11,y+3,w=2)
  if not self.small:self.line(W,x+2,y+16,x+2,y+14,x+5,y+11)
 def glass(self):
  self.line(K,17,17,28,28,w=6);self.line(O,19,19,28,28,w=4);self.line(Y,20,19,28,27,w=2)
  self.oval(1,1,22,22,S);self.oval(3,3,20,20,C,N)
  self.line(W,6,11,8,7,12,6,w=2)
  if not self.small:self.line(T,12,18,16,16,18,12,w=2)
 def pen(self):
  self.poly(Y,2,29,5,20,23,2,26,2,30,6,30,8,11,26)
  self.poly(S,2,29,5,20,11,26)
  self.poly(R,19,6,23,2,26,2,30,6,26,12)
  self.line(K,2,29,5,26,w=2)
  if not self.small:self.line(W,7,20,19,8);self.line(O,11,24,24,11)
 def face(self,kind):
  q=self.box;l=self.line;p=self.poly;o=self.oval;v=self.bevel;u=self.label;small=self.small
  if kind=='group':
   v(2,7,29,28);q(4,9,27,12,N);q(5,10,10,11,C)
   for x,c in [(5,T),(13,B),(21,R)]:
    q(x,15,x+5,20,c,K)
    if not small:l(W,x+1,19,x+1,16,x+4,16);q(x,23,x+5,24,D)
    if self.n>=64:l(K,x+3,17,x+3,19,w=.5);l(K,x+2,18,x+4,18,w=.5)
  elif kind=='notepad':
   v(5,4,27,30,T,C,N);q(3,3,25,27,W,K);q(4,4,24,9,T)
   for x in range(7,25,6):q(x,1,x+1,6,S,K);l(W,x,2,x,4)
   for y in range(13,25,5 if small else 4):l(N,8,y,20 if y<20 else 15,y)
   if not small:l(R,6,10,6,26)
   if self.fine:
    for x in range(7,25,6):l(K,x+.5,1,x+.5,5,w=.6);l(S,x+1,2,x+1,5,w=.5)
    for y in range(15,24,4):l(S,8,y,21,y,w=.45)
  elif kind=='calculator':
   v(4,1,27,30);q(7,4,24,11,N,K);q(8,5,23,10,T)
   if not small:u('123' if self.fine else '42',C,10,5,13,6)
   else:l(C,14,8,21,8)
   for y in ([14,21] if small else [13,18,23]):
    for x in ([7,14,21] if small else [7,12,17,22]):
     c=(R if y<16 else T) if x>=21 else W
     q(x,y,x+(4 if small else 3),y+(4 if small else 3),c,K)
     if self.fine:
      l(D,x+.6,y+2.35,x+2.35,y+2.35)
      l(W,x+.6,y+.6,x+2.2,y+.6)
      if self.n>=80:u('789+456-123+'[((y-13)//5)*4+(x-7)//5],K if c==W else W,x+1,y+.8,2,2)
  elif kind=='clock':
   o(2,2,30,30,D);o(1,1,29,29,T);o(4,4,26,26,W,N)
   if not small:
    for j in range(12):
     x=15+round(9*math.sin(j*math.pi/6));y=15-round(9*math.cos(j*math.pi/6))
     q(x,y,x+(j%3==0),y+(j%3==0),N)
   if self.n>=64:
    for j in range(60):
     if j%5:
      x=15+9.75*math.sin(j*math.pi/30);y=15-9.75*math.cos(j*math.pi/30);q(x,y,x+.22,y+.22,D)
   l(K,9,11,15,15,21,7,w=2)
   if not small:l(R,15,15,19,22)
   o(14,14,16,16,R,None)
  elif kind in ['computer','terminal','display','command','desktop','sleep']:
   self.screen(kind in ['terminal','command'])
   if self.fine:
    for x in range(6,15,2):l(D,x,21,x,21.6,w=.5)
    l(K,8,27,23,27,w=.4)
   if kind=='sleep':q(5,7,26,18,N);o(9,7,18,16,Y,None);o(13,7,20,13,N,None)
   if kind=='display':q(5,7,26,18,T);q(8,9,23,15,N);q(9,10,22,14,C)
   if kind=='desktop':q(5,7,26,18,T);q(7,9,10,12,Y);q(7,14,10,17,W);q(5,17,26,18,S)
  elif kind=='control':
   v(1,4,30,27)
   for y,x,c in [(9,10,R),(15,21,T),(21,14,B)]:
    q(5,y,26,y+1,K);l(W,5,y+2,26,y+2);q(x-2,y-2,x+2,y+3,c,K)
    if not small:l(W,x-1,y+1,x-1,y-1,x+1,y-1)
    if self.fine:
     for i in range(5,27,3):
      if abs(i-x)>3:l(D,i,y-2,i,y-1,w=.5)
     l(K,x,y-1,x,y+1,w=.55)
  elif kind in ['programs','window','run','taskbar','tasklist','tasks','classic','samewindow','windows','properties']:
   if kind=='windows':v(1,1,24,22);q(3,3,22,6,T);v(7,9,30,30);q(9,11,28,15,N);q(9,17,28,28,W)
   else:
    self.window()
    if kind=='programs':
     for i,c in enumerate([T,R,Y,B,G,P]):
      x=6+i%3*7;y=14+i//3*6
      if self.n<=18:q(x,y,x+3,y+3,c)
      else:q(x,y,x+4,y+4,c,K)
      if self.fine:l(W,x+1,y+3,x+1,y+1,x+3,y+1,w=.55)
    elif kind=='run':l(T,7,15,10,18,7,21,w=2);l(K,13,21,22,21);q(17,24,26,26,S,K)
    elif kind=='taskbar':q(3,21,28,26,T);q(4,22,11,25,Y,K);q(5,12,16,21,S,K)
    else:
     if kind in ['tasks','tasklist','properties','window']:q(4,13,10,25,C if kind=='window' else S)
     if kind=='samewindow':q(5,14,19,24,S,K);q(6,15,18,17,T)
     elif kind!='window':
      for y in range(14,25,4):q(6 if kind=='classic' else 12,y,25,y+1,N if y==14 else D)
     if kind=='properties':q(5,14,10,17,Y,K);q(5,20,10,23,T,K)
  elif kind=='cabinet':
   p(T,2,7,9,2,30,2,30,24,24,29,2,29);p(C,2,7,9,2,30,2,24,7)
   v(2,7,24,29,T,C,N)
   for y in [9,19]:
    v(4,y,22,y+8,Y,W,O);q(10,y+2,16,y+5,S,K)
    if self.fine:l(W,11,y+3,15,y+3,w=.65);l(M,9,y+6,17,y+6,w=.5)
    if self.n<19:q(5,y+1,20,y+6,Y);q(11,y+3,15,y+4,K)
  elif kind=='calendar':
   v(2,4,29,29);q(4,6,27,27,W);q(3,5,28,11,M);q(4,6,27,9,R)
   for x in (8,21):q(x,1,x+2,7,S,K)
   u('7' if small else '17',N,6,14,20,11)
   if self.n>=64:u('MON',W,11,6,10,4)
  elif kind=='contacts':
   self.book();q(26,5,29,10,R,K);q(26,11,29,16,Y,K);q(26,17,29,22,C,K)
   o(13,6,20,13,Y);p(W,11,21,11,17,14,14,20,14,23,17,23,21)
  elif kind=='charmap':
   v(1,2,30,29)
   if small:u('A',N,5,5,22,22)
   else:
    for j,t in enumerate('A7?Z'):
     x=3+j%2*13;y=4+j//2*12;q(x,y,x+12,y+11,N if not j else W,D);u(t,Y if not j else K,x+2,y+1,9,10)
  elif kind in ['clipboard','paste']:
   v(4,4,27,30,O,Y,M);q(7,7,24,27,W,K);v(10,2,21,8)
   for y in (13,18,23):l(T,10,y,12,y+1,14,y-2);l(D,16,y,21,y)
  elif kind in ['paint','palette']:
   o(1,6,25,28,Y);o(14,17,20,23,X)
   for x,y,c in [(5,16,G),(9,10,R),(17,10,B),(7,22,P)]:o(x-2,y-2,x+2,y+2,c)
   if kind=='paint':
    p(O,15,19,26,2,30,1,29,6,18,21);l(Y,18,17,28,3);p(T,9,27,13,20,17,18,20,21,17,26);l(C,12,25,15,21)
  elif kind in ['write','sysedit','pif']:
   self.paper(3,1,24,28)
   if kind=='write':u('W',N,5,5,10,11)
   else:
    for y in [6,10,14]:l(T,6,y,14,y)
   for y in [18,22]:l(D,6,y,15,y)
   self.stamp({'write':'pen','sysedit':'gear','pif':'window'}[kind],12,12,20)
  elif kind=='warning':
   p(Y,1,26,14,2,17,2,30,26,30,28,1,28)
   if not small:l(W,4,25,15,4,17,7);l(O,4,27,29,27,19,8)
   q(14,10,17,19,K);q(14,22,17,25,K)
  elif kind=='recorder':
   v(1,5,30,26);q(4,8,27,19,T,K)
   for x in (10,21):o(x-4,9,x+4,17,W);o(x-1,12,x+1,14,K,None)
   q(6,22,15,23,K);o(22,20,26,24,R)
  elif kind in ['printer','print','printfile','netprint','fax','netfax']:
   q(7,1,24,14,W,K);l(D,10,5,20,5);l(D,10,8,18,8)
   p(D,1,15,6,10,25,10,30,15,30,24,1,24)
   p(S,2,15,6,11,25,11,29,15);v(1,15,30,24)
   q(5,19,26,23,K);q(23,17,26,18,G);q(24,17,25,17,L)
   p(W,8,21,23,21,26,29,5,29)
   if not small:l(T,10,24,20,24);l(D,9,26,18,26)
   if self.fine:
    for x in range(5,14,2):l(D,x,17,x,18,w=.5)
    l(S,8,22,22,22,w=.65)
   if 'fax' in kind:q(2,5,6,19,N,K);q(1,4,7,9,T,K);q(1,15,7,20,T,K)
   if kind.startswith('net'):q(7,24,23,26,T)
   if kind=='printfile':q(7,24,23,26,B)
  elif kind=='package':
   p(Y,2,8,12,2,29,6,29,23,19,29,2,25);p(O,19,12,29,6,29,23,19,29);l(K,2,8,19,12)
   p(S,9,10,19,4,23,5,13,11,13,27,9,26);l(W,10,12,10,24)
  elif kind=='solitaire':
   p(W,1,7,15,2,22,22,7,27);p(R,4,10,7,6,11,9,8,13,e=M)
   q(11,7,29,30,W,K);p(K,14,17,20,11,26,17,25,21,21,20,22,24,18,24,19,20,15,21)
   if not small:q(13,9,15,11,R);q(25,26,27,28,R)
  elif kind=='mine':
   for i in range(4):
    a=round(14*math.cos(i*math.pi/4));b=round(14*math.sin(i*math.pi/4));l(K,16-a,16-b,16+a,16+b,w=3)
   o(5,5,26,26,K);o(8,7,21,19,D,None);o(10,9,15,13,W,None);o(18,18,22,22,R,None)
  else:return False
  return True
 def other(self,k):
  q=self.box;l=self.line;p=self.poly;o=self.oval;v=self.bevel;u=self.label;small=self.small
  if k in ['folder','open','explorer','documents','pictures','movies','tunes','archive','outlinefolder','whitesheet']:
   if k in ['outlinefolder','whitesheet']:
    p(W if k=='whitesheet' else X,2,8,4,5,12,5,16,9,29,9,29,27,2,27,e=N)
   else:self.folder(k in ['open','explorer'])
   if k=='archive':
    q(13,10,18,26,N)
    for y in range(11,26,4):q(13,y,15,y+1,W);q(16,y+2,18,y+3,S)
   if k in ['explorer','documents','pictures','movies','tunes']:
    self.stamp(dict(explorer='search',documents='text',pictures='photo',movies='film',tunes='music')[k],13,12,19)
  elif k in ['file','text','files','pages','richtext','copy','font','truetype','type1','config','whitesheet']:
   if k in ['files','pages','copy']:
    self.paper(2,1,20,24,S);self.paper(8,6,28,30)
    if k=='copy':self.stamp('add',15,15,16)
    if k=='pages':
     for y in range(16,28,4):l(N,11,y,24,y)
   else:self.paper()
   if k in ['text','richtext','config']:
    for y in range(11,27,5 if small else 3):l(N if k=='config' else D,9,y,18 if y>22 else 22,y)
    if k=='richtext':q(8,4,16,13,T,K);l(Y,10,10,13,6,15,10)
    if k=='config':self.stamp('gear',13,14,18)
   if k in ['font','truetype','type1']:u({'font':'A','truetype':'TT','type1':'T1'}[k],N,8,12,15,13)
  elif k in ['floppy','save','floppy5']:
   c=N if k!='floppy5' else D
   p(c,3,2,25,2,29,6,29,29,3,29);q(8,2,23,12,S,K);q(17,4,20,10,K)
   q(7,15,25,29,W,K);q(8,16,24,19,T)
   if not small:l(D,10,22,22,22);l(D,10,25,18,25)
   if k=='floppy5':o(8,5,23,20,D);o(12,9,19,16,K);q(14,19,17,26,K)
  elif k in ['removable','disk','drive','optical','zipdrive','jaz','server','tower','scanner','case']:
   if k in ['server','tower']:
    v(6,1,25,30,D if k=='server' else S)
    for y in [4,10,16]:
     q(8,y,23,y+4,N,K);q(10,y+2,12,y+2,L)
    o(15,23,20,28,T)
   elif k=='case':
    v(9,3,22,12);q(12,6,19,9,X);v(1,9,30,27,T,C,N);l(K,2,18,29,18);q(13,16,18,20,Y,K)
   else:
    p(S,1,17,8,7,24,7,30,17,30,25,1,25)
    l(W,3,16,9,8,23,8);v(1,17,30,25,D if k in ['zipdrive','jaz'] else S)
    q(5,20,21,21,N);q(24,20,26,21,L if k!='jaz' else R)
    if k in ['disk','drive']:p(W,8,14,12,9,22,9,25,14,e=D);l(T,13,11,20,11)
    if k=='optical':self.stamp('cd',9,0,20,False)
    if k=='scanner':p(T,4,15,7,3,24,3,27,15);p(W,6,13,9,5,22,5,25,13,e=D);l(C,4,16,27,16,w=2)
    if k in ['removable','zipdrive','jaz']:q(10,10,22,13,T if k=='removable' else P,K)
  elif k in ['cd','dvd','cdrom','cdr','cdrw','dvdram','dvdr','dvdrom','dvdrw']:
   o(2,2,29,29,S);o(4,4,27,27,W,D);o(6,6,25,25,S,None)
   p(C,4,10,9,5,26,21,22,26,e=None);p(Y,4,21,7,25,26,8,22,5,e=None)
   o(11,11,20,20,W,T);o(13,13,18,18,X)
   if k!='cd':
    text={'cdrom':'CD','cdr':'R','cdrw':'RW','dvdram':'RAM','dvdr':'DR','dvdrom':'DVD','dvdrw':'DW','dvd':'DVD'}[k]
    q(6,20,29,29,N if k.startswith('dvd') else T,K);u(text if self.n>=22 else text[-1],W,8,22,20,6)
    if k=='dvdrom':q(8,27,27,28,C)
  elif k in ['chip','memory','sd','cf','smartmedia']:
   if k=='chip':
    for i in [7,12,17,22]:q(i,2,i+2,29,S,K);q(2,i,29,i+2,S,K)
    v(5,5,26,26,D,S,K);q(10,10,21,21,N,K);o(8,8,10,10,W,None)
   else:
    p(T if k in ['cf','sd'] else N,5,2,21,2,27,8,27,29,5,29)
    for x in range(8,22,4):q(x,4,x+2,11,Y)
    q(7,14,25,26,W,K);u(dict(sd='SD',cf='CF',memory='M',smartmedia='SM')[k],N,8,16,17,9)
  elif k in ['globe','web','browser','network','net']:
   if k in ['network','net']:
    l(K,16,9,16,17,7,17,7,23,w=3);l(T,16,9,16,17,7,17,7,23);l(K,16,17,24,17,24,23,w=3)
    for x,y in [(10,2),(1,20),(18,20)]:
     v(x,y,x+12,y+8);q(x+2,y+2,x+10,y+6,N,K);l(C,x+3,y+3,x+7,y+3);q(x+3,y+9,x+9,y+10,K)
   else:
    o(1,1,30,30,N);o(3,2,27,27,B,None)
    p(G,4,10,9,5,15,4,15,8,10,10,13,14,8,15,e=None)
    p(L,11,16,16,16,19,19,14,25,13,22,e=None)
    p(G,21,7,26,10,27,16,24,18,22,15,19,13,e=None)
    l(C,6,12,10,6,15,4,w=2)
    if k!='globe':l(Y,3,19,7,23,18,20,28,10,28,7,w=2)
    if k=='browser':self.stamp('cursor',15,14,17,False)
  elif k=='search':self.glass()
  elif k in ['help','info','question','power','shutdown','ban','whiteban','access','play','pause','add','minus','close','cross','check','spark','star','pin']:
   if k in ['help','info','question']:
    o(1,1,30,30,N);o(3,2,27,27,B if k=='help' else T,None)
    if not small:l(C,6,11,10,6,14,5)
    if k=='info':q(14,13,17,23,W);q(14,7,17,10,W);q(11,22,20,24,W)
    else:u('?',W,8,7,16,19)
   elif k in ['power','shutdown']:
    if k=='shutdown':v(1,1,30,30,M,R,K)
    o(4,5,27,28,R);o(7,8,24,25,W,None);o(10,11,21,22,R,None);q(13,4,18,13,R);q(14,3,17,14,W)
   elif k in ['ban','whiteban']:
    c=R if k=='ban' else W;o(1,1,30,30,c);o(6,6,25,25,X);l(K,7,24,24,7,w=6);l(c,7,24,24,7,w=4)
   elif k=='access':
    o(1,1,30,30,N);o(13,4,18,9,W,None);l(W,6,10,15,12,25,10,w=3);l(W,15,12,15,17,10,24,w=3);l(W,15,17,21,24,w=3)
   elif k=='play':p(L,6,2,28,16,6,29);l(G,8,26,24,16)
   elif k=='pause':q(6,4,12,27,C,K);q(19,4,25,27,C,K)
   elif k=='spark':p(Y,16,0,20,11,31,16,20,20,16,31,11,20,1,16,11,11);l(R,4,3,7,6,w=2)
   elif k=='star':p(Y,16,1,20,11,31,12,22,19,25,30,16,24,6,30,9,19,1,12,12,11);l(O,8,27,16,22,23,27)
   elif k=='pin':p(R,11,3,28,20,21,20,10,30,13,18,3,13,11,11);l(K,2,29,12,19,w=2)
   elif k in ['add','minus']:
    q(2,12,29,19,L if k=='add' else R,K)
    if k=='add':q(12,2,19,29,L,K);q(10,13,21,18,L)
   elif k=='check':
    p(L,1,16,6,11,12,18,26,2,31,6,12,28);l(G,6,20,12,26,28,7)
   else:
    for c,t in [(K,7),(R,4)]:
     l(c,5,5,26,26,w=t);l(c,5,26,26,5,w=t)
  elif k in ['right','left','upload','up','down','smalldown','upwhite','upsoft','download','caretup','caretdown','eject','more','undo','share','shortcut','move','flow','sync','refresh','update']:
   if k in ['sync','refresh','update','flow']:
    if k=='update':self.stamp('globe',5,5,22,False)
    p(C,2,15,2,6,6,9,12,3,22,3,27,8,15,7,10,11,14,15)
    p(L,29,16,29,25,25,22,19,28,9,28,5,23,16,24,21,20,17,16)
    if k=='flow':q(2,20,10,28,T,K);q(21,3,29,11,N,K)
   elif k in ['share','shortcut','undo','move']:
    p(G if k=='share' else B,2,28,3,18,8,11,16,9,16,2,30,14,16,25,16,18,10,19,5,23)
    l(C,4,19,9,12,17,10)
    if k=='undo':self.flip('left')
    if k=='move':q(2,22,11,30,S,K)
   elif k in ['caretup','caretdown','eject']:
    p(W if 'caret' in k else Y,3,21,15,7,28,21,e=N)
    if k=='eject':q(3,23,28,27,S,K)
    if k=='caretdown':self.flip('vertical')
   elif k=='more':
    for x in [4,15]:l(K,x,7,x+9,16,x,25,w=5)
   else:
    p(W if k=='upwhite' else S if k=='upsoft' else C if k in ['download','smalldown'] else L,3,12,16,12,16,3,30,16,16,28,16,20,3,20)
    l(G,4,19,17,19,17,25,28,16)
    self.flip('up' if k.startswith('up') else 'down' if 'down' in k else k)
    if k in ['download','upload']:q(4,28,28,31,N,K)
  elif k=='wait':v(6,2,25,6);v(6,25,25,29);p(Y,8,6,23,6,17,16,23,25,8,25,14,16)
  elif k in ['bin','full','trash']:
   p(S,5,9,26,9,23,29,8,29)
   for x in [10,15,20]:l(D,x,12,x+1,26,w=2);l(W,x-1,12,x,26)
   if k=='full':p(W,5,13,4,5,11,8,14,1,23,6,28,3,25,15);q(4,10,27,13,T,K)
   else:v(11,3,20,8);v(3,7,28,11,T,C,N)
  elif k=='tree':q(13,16,18,30,O,K);o(3,6,20,20,G);o(12,6,29,22,G);o(8,1,22,17,L);l(O,8,13,16,21,22,14,w=2)
  elif k in ['lock','key','keys','security','shield']:
   if k=='lock':
    o(7,1,24,22,S);o(11,5,20,18,X);v(4,12,27,29,Y,W,O);o(13,16,18,21,K);q(14,20,17,25,K)
   elif k in ['shield','security']:
    p(T,3,5,15,1,28,5,26,20,22,26,15,30,8,26,4,20);p(Y,15,3,26,6,25,18,21,24,15,28,e=None);l(W,5,7,13,4)
    if k=='security':self.stamp('check',7,8,18)
   else:
    if k=='keys':v(12,8,20,29)
    p(Y,9,17,17,9,29,21,29,28,24,28,24,24,20,24,20,21,16,21);o(1,2,18,19,Y);o(5,6,11,12,X);l(W,14,11,26,23)
  elif k in ['gear','settings','tools']:
   if k=='tools':
    l(K,6,26,25,6,w=7);l(S,6,26,25,6,w=4);o(17,1,30,14,S);p(X,20,1,23,8,28,5,30,1,e=None)
    l(K,6,6,25,25,w=5);l(S,6,6,25,25,w=2);l(R,18,18,25,25,w=6)
   else:
    pts=[]
    for i in range(32):
     h=i*math.pi/16;r=15 if i%4 in [0,1] else 11
     pts.extend((round(15.5+r*math.cos(h)),round(15.5+r*math.sin(h))))
    p(Y if k=='gear' else S,*pts);o(8,8,23,23,O if k=='gear' else D);o(11,11,20,20,X)
  elif k in ['blocks','chart','pie','grid','tiles','squares','layout','columns','details','list','listlines','rows','smalllist','sideleft','sideright','bottom','preview','below','belowshort','belowbold','border','borderbold','rounded','roundedbold','select','lines','linesgray','lineslight','linesdark','dotblack','dotdark','filter']:
   if k.startswith('dot'):o(6,6,25,25,K if k=='dotblack' else N)
   elif k=='pie':o(2,5,26,29,T);p(Y,15,16,15,1,24,3,30,11,30,16)
   elif k=='chart':
    l(N,7,8,7,23,24,23,24,14,7,14,w=2)
    for x,y,c in [(2,2,R),(19,9,T),(2,19,Y)]:v(x,y,x+9,y+9,c)
   elif k=='filter':p(C,1,4,30,4,19,17,19,25,13,29,13,17)
   elif k in ['blocks','grid','tiles','squares']:
    d=3 if k=='grid' else 2
    for j in range(d*d):
     x=2+j%d*(28//d);y=2+j//d*(28//d);r=28//d-3
     v(x,y+(3 if k=='blocks' and j%2 else 0),x+r,y+r,[T,Y,S,R][j%4] if k!='squares' else W)
   elif k.startswith('lines'):
    c={'lines':T,'linesgray':D,'lineslight':W,'linesdark':K}[k];q(1,2,30,29,N if c==W else S if c==K else W,D)
    for y in (6,12,18,24):q(5,y,26,y+1,c)
   elif k in ['border','borderbold','rounded','roundedbold','select']:
    edge=N if k=='select' else K
    if k.startswith('rounded'):p(W,4,8,8,4,23,4,27,8,27,23,23,27,8,27,4,23,e=edge)
    else:q(3,4,28,27,C if k=='select' else W,edge)
    if 'bold' in k:q(5,6,26,25,W,K)
   elif k.startswith('below'):
    q(3,3,28,20,C,N);l(K,5,24,26,24,w=3 if k=='belowbold' else 1);l(D,9 if k=='belowshort' else 5,28,22 if k=='belowshort' else 26,28)
   else:
    v(1,3,30,28);q(3,5,28,26,W)
    if k=='sideleft':q(3,5,10,26,T)
    elif k=='sideright':q(21,5,28,26,T)
    elif k=='bottom':q(3,20,28,26,T)
    elif k=='layout':q(3,5,28,11,T);q(3,13,10,26,S)
    elif k=='columns':q(14,5,17,26,N);q(5,8,11,22,T);q(20,8,26,22,T)
    elif k=='preview':q(4,6,27,19,T);q(7,22,24,24,N)
    else:
     for y in range(6,25,7 if k in ['list','rows'] else 5):
      q(5,y,9,y+2,N if k!='rows' else R);q(12,y,21 if k=='smalllist' else 26,y+1,D)
      if k=='details':q(18,y,20,y+1,W)
      if k=='listlines':q(5,y,12,y+1,D)
  else:return False
  return True
 def flip(self,how):
  a=self.d[:];n=self.n
  for y in range(n):
   for x in range(n):
    k={'vertical':(n-1-y)*n+x,'left':y*n+n-1-x,'up':x*n+n-1-y,'down':(n-1-x)*n+y}.get(how,y*n+x)
    self.d[y*n+x]=a[k]
 def media(self,k):
  q=self.box;l=self.line;p=self.poly;o=self.oval;v=self.bevel;u=self.label;small=self.small
  if k=='blank':return
  if k in ['mouse','single','double']:
   if k!='mouse':l(T,7,5,9,10,5,9,2,7,w=2)
   l(K,16,8,16,4,22,1,w=2);o(6,5,25,30,S);l(W,8,19,9,11,13,7);l(K,7,16,24,16);l(K,16,6,16,16)
   if k!='mouse':q(10,9,14,14,R)
   if k=='double':q(18,9,22,14,R)
  elif k in ['keyboard','rename']:
   if k=='rename':q(1,10,29,23,W,K);q(4,13,17,20,B);l(K,18,4,25,4,22,4,22,28,18,28,25,28,w=2)
   else:
    v(0,7,31,25)
    for y in range(10,20,4):
     for x in range(3,29,4):q(x,y,x+2,y+2,W,K)
    q(8,21,23,23,W,K)
  elif k in ['pen','pencil','edit']:self.pen()
  elif k in ['book','history']:self.book(B if k=='history' else M);self.stamp('clock' if k=='history' else 'file',10,7,16,False)
  elif k=='cursor':p(W,4,1,26,18,17,18,24,28,18,31,12,21,5,27)
  elif k in ['tag','erase']:
   p(Y if k=='tag' else F,2,16,16,2,28,2,28,14,14,28);o(19,5,24,10,W)
   if k=='erase':p(S,2,16,9,9,21,21,14,28)
  elif k in ['cut','scissors']:
   p(S,3,2,17,14,24,24,20,25,4,8);p(W,28,2,27,8,11,25,7,24)
   for x in [3,18]:o(x,18,x+10,29,T);o(x+3,21,x+7,26,X)
   o(13,13,18,18,Y)
  elif k in ['plug','usb','unplug','link']:
   if k=='link':
    for x,y in [(2,11),(12,2)]:o(x,y,x+16,y+17,T);o(x+4,y+4,x+12,y+13,X)
    l(K,10,22,21,10,w=6);l(Y,10,22,21,10,w=3)
   else:
    q(10,1,21,12,S,K);q(12,4,14,7,K);q(17,4,19,7,K);v(6,11,25,29,T,C,N);l(Y,12,15,12,23,19,23,19,15,w=2)
    if k=='unplug':self.stamp('left',1,12,18)
  elif k in ['user','users']:
   if k=='users':self.head(1,3,T);self.head(15,9,B)
   else:self.head(8,6,T)
  elif k=='home':v(5,13,26,29,Y,W,O);p(R,1,15,15,2,30,15,25,15,15,7,6,15);q(8,17,13,23,C,K);q(16,16,23,29,T,K);q(18,22,19,23,Y)
  elif k=='mail':v(1,6,30,26,W,W,D);l(T,2,24,15,13,29,24);p(S,2,7,29,7,16,19);l(W,4,8,16,17,27,8);o(13,15,18,20,R)
  elif k in ['speaker','volume','mute']:
   p(S,2,10,9,10,18,3,18,28,9,21,2,21);q(3,11,8,20,T,K);l(W,11,12,16,8,16,22)
   if k=='mute':self.stamp('cross',13,9,18)
   else:
    l(N,21,11,24,15,21,20,w=2)
    if k=='volume':l(T,25,6,30,15,25,25,w=2)
  elif k in ['music','score']:
   p(N,8,23,8,7,27,2,27,21,24,21,24,9,11,12,11,24);l(C,10,9,25,5)
   o(1,20,11,28,T);o(17,16,27,24,T)
   if k=='score':l(T,1,13,6,13);l(T,1,16,6,16)
  elif k in ['wifi','wireless']:
   for j in [0,5,10]:
    a=1+j;b=10+j
    l(N if j!=5 else T,a,b,10+j//2,b-5,21-j//2,b-5,30-j,b,w=3)
   o(12,22,19,29,T)
  elif k in ['battery','player','phone','mobile','pda']:
   if k=='battery':q(12,1,19,3,K);v(7,3,24,30);q(10,10,21,27,G,K);q(11,12,13,26,L)
   else:
    if k=='phone':q(8,0,10,8,K)
    v(7,4 if k=='phone' else 1,24,30,T,C,N);q(9,7 if k=='phone' else 4,22,17 if k=='phone' else 22,N,K)
    if k in ['player','pda']:self.stamp('music' if k=='player' else 'text',10,6,12,False)
    else:l(C,11,13,15,9,19,12)
    if k=='phone':
     for y in [19,23,26]:
      for x in [10,14,18]:q(x,y,x+2,y+1,W)
    else:o(14,24,17,27,W)
  elif k in ['camcorder','video','camera']:
   if k=='camera':
    q(9,4,19,10,D,K);q(4,6,7,9,R,K);v(1,8,30,26);q(2,14,29,23,T);o(8,10,23,25,S);o(11,13,20,22,N);q(13,15,15,17,C);q(24,10,27,12,Y,K)
   else:
    if k=='camcorder':o(3,1,14,12,D);o(13,1,24,12,S)
    p(T,19,15,30,8,30,25,19,19);v(1,10,22,26);q(4,14,18,21,N);q(7,16,9,18,R)
  elif k in ['film','multimedia']:
   v(3,1,28,30,D,S,K)
   for y in range(4,29,5):q(5,y,7,y+2,W);q(24,y,26,y+2,W)
   for y in [4,17]:q(9,y,22,y+10,C,K);p(T,10,y+9,15,y+4,21,y+9,e=None)
   if k=='multimedia':self.stamp('music',12,13,19)
  elif k in ['photo','photos','slideshow']:
   if k=='slideshow':l(K,16,5,16,25,7,30,16,25,25,30,w=2)
   if k=='photos':v(1,1,26,22,T)
   v(3,5,30,25,W);q(6,8,27,22,C,N);o(19,9,24,14,Y,None)
   p(G,7,20,13,12,19,18,22,15,26,20,26,21,7,21,e=None);l(L,7,20,13,12,18,17)
  else:raise KeyError(k)

# 8-pixel silhouettes: a single mark replaces the internal windows and type.
micro={
'group':'......../kkkkkkkk/kcccccnk/kwwwwwwk/krktkbkk/kssssssk/kkkkkkkk/........',
'notepad':'.k.k.k../kckckck./ktttttk./kwwwwwk./kwddwwk./kwwwwwk./kwdddwk./kkkkkkk.',
'calculator':'.kkkkkk./.kccctk./.kkkkkk./.kwkwrk./.kkkkkk./.kwkwtk./.kdkddk./.kkkkkk.',
'clock':'..kkkk../.kwwwwk./kwwwwkwk/kwkwkwwk/kwwkwwwk/kwwwrwwk/.kwwwwk./..kkkk..',
'disk':'......../..kkkk../.kwwwsk./kssssdsk/kkkkkkkk/kskkklsk/kkkkkkkk/........',
'floppy':'kkkkkkk./knwskwnk/knwskwnk/knnnnnnk/knwwwwnk/knttttnk/knwwwwnk/kkkkkkkk',
'mail':'......../kkkkkkkk/kwsssswk/kwksskwk/kwwkkwwk/kwwwwwwk/kkkkkkkk/........',
'home':'...r..../..rrr.../.rryrr../rryyyrrk/.kyyyyk./.kytkyk./.kytkyk./.kkkkkk.',
'computer':'......../kkkkkkkk/knnnnnnk/knnctctk/kctttttk/ksssssgk/.kkkkkk./..kssk..',
'control':'......../kkkkkkkk/ksrddssk/kdrdwssk/ksdddbsk/kswwwbsk/kkkkkkkk/........',
'programs':'kkkkkkkk/kcccccnk/kkkkkkkk/krkgybsk/kssssssk/ktkykrsk/kddddddk/kkkkkkkk',
'cabinet':'..kkkkkk/.kcccctk/kkkkkktk/kywwyktk/kkkkkktk/kywwyktk/kkkkkkk./........',
'calendar':'.k...k../krkrrkrk/krrrrrrk/kwwwwwwk/kwkkkwwk/kwwkwwwk/kwwkwwwk/kkkkkkkk',
'contacts':'.kkkkkk./.kttttkr/.ktyytkr/.ktyytkc/.ktwwtkc/.kwwwwky/.kttttky/.kkkkkk.',
'charmap':'kkkkkkkk/kwwwwwwk/kwwkkwwk/kwkwwkwk/kwkkkkwk/kwkwwkwk/kwwwwwwk/kkkkkkkk',
'clipboard':'..kkkk../.kyssyk./.kwwwwk./.kwttwk./.kwwwwk./.kwttwk./.kwwwyk./.kkkkkk.',
'paint':'......kk/..kkkkyk/.kyrykky/kyyykyyk/kgkktyyk/kyttybkk/.kyyyyk./..kkkk..',
'write':'.kkkk.../.kwwkk../.kwkwkk./.kwwwwk./.kwwwkyk/.kwwkyk./.kwkykk./.kkkkkk.',
'sysedit':'.kkkk.../.kwwkk../.kwkwkk./.kwwwwk./.kwkykyk/.kwwykyk/.kwkkykk/.kkkykyk',
'warning':'...kk.../...kk.../..kyyk../..kkyk../.kykyyk./.kyyyyk./kyykyyyk/kkkkkkkk',
'recorder':'......../kkkkkkkk/ktwwtwwk/ktkktkkk/ktwwtwwk/kssddsrk/kkkkkkkk/........',
'printer':'..kkkk../..kwwk../.kkwwkk./kssssssk/kskkksgk/kkwwwkkk/.kwwwwk./.kkkkkk.',
'terminal':'......../kkkkkkkk/kttttttk/kkckkkkk/kkkckkkk/kkckwwkk/kssssssk/kkkkkkkk',
'package':'..kkkk../.kyywkk./kyywyyok/kkywykok/kykwkkok/kyywyook/koywook./.kkkkk..',
'pif':'.kkkk.../.kwwkk../.kwwwwk./.kwkkkkk/.kwkccnk/.kwkwwwk/.kwkkkkk/.kkkkk..',
'solitaire':'..kkk.../.kwrkkkk/kwrkwkwk/krwkklkk/.kwkkkkk/.kwkwkwk/..kkwwwk/...kkkkk',
'mine':'...k..../.k.k.k../..kkkk../.kkwkkk./kkkkkkkk/.kkkkrk./..kkkk../.k.k..k.',
'folder':'......../.kkk..../kyyykkk./kwwwwwwk/kyyyyyok/kyyyyyok/kyyyyook/kkkkkkkk',
'open':'......../.kkk..../kyyykkk./kwwwwwkk/kkkyyyyk/kkwyyyok/kyyyyok./kkkkkkk.',
'file':'.kkkk.../.kwwkk../.kwwksk./.kwwwwk./.kwwwwk./.kwwwwk./.kwwwwk./.kkkkkk.',
'window':'......../kkkkkkkk/kcccnnwk/kkkkkkkk/kwwwwwwk/kwwwwwwk/kkkkkkkk/........',
'zipdrive':'......../..kkkk../.kttttk./kttttttk/kkkkkkkk/kfkkkrfk/kkkkkkkk/........',
'removable':'......../..kkkk../.kttttk./kttttttk/kkkkkkkk/kskkklsk/kkkkkkkk/........',
'chip':'.k.k.k../kkkkkkk./ktttttkk/ktnnntk./ktnnntkk/ktttttk./kkkkkkk./.k.k.k..',
'keyboard':'......../......../kkkkkkkk/kwkwkwkk/kkwkwkwk/kswwwwsk/kkkkkkkk/........',
'server':'.kkkkkk./.ktlltk./.kkkkkk./.kslsdk./.kkkkkk./.kslsdk./.kddddk./.kkkkkk.',
'tower':'.kkkkkk./.kwsssk./.kkkksk./.ksddsk./.kssssk./.kstkdk./.ksdddk./.kkkkkk.',
'belowbold':'kkkkkkkk/kcccccck/kcccccck/kcccccck/kkkkkkkk/......../.kkkkkk./.kkkkkk.',
'text':'.kkkk.../.kwwkk../.kwdwsk./.kwwwwk./.kwddwk./.kwwwwk./.kwddwk./.kkkkkk.',
'bin':'..kkkk../.kttttk./kkkkkkkk/.kwsdsk./.kwsdsk./.kwsdsk./..kddk../..kkkk..',
'full':'..kwk.r./.kwyrkk./kkkkkkkk/.kwsdsk./.kwsdsk./.kwsdsk./..kddk../..kkkk..',
'search':'.kkkk.../kcwwck../kcwtck../kcttck../kccctk../.kkkkkk./.....kyk/......kk',
'key':'.kkk..../kyyyk.../kykyk.../kyyyk.../.kkkyk../....kyk./....kkyk/......kk',
'pen':'......kr/.....krk/....kyk./...kyk../..kyk.../.kyk..../.kk...../k.......',
'net':'..kkkk../..kcck../..kkkk../...k..../.kkkkkk./kkk..kkk/kck..kck/kkk..kkk',
'check':'......kg/.....kgk/....kgk./kk.kgk../kgkgk.../.kgk..../..k...../........',
'cross':'......../.r....r./..r..r../...rr.../...rr.../..r..r../.r....r./........',
'gear':'...kk.../.kkyykk./.kyyyyk./kyykkyyk/kyykkyyk/.kyyyyk./.kkyykk./...kk...',
'cd':'..kkkk../.kwccwk./kwssscwk/kcs..ssk/kss..syk/kwcssywk/.kwyywk./..kkkk..',
'photo':'......../kkkkkkkk/kccccyyk/kccgccck/kcggcggk/kggggggk/kkkkkkkk/........',
'user':'..kkkk../..kyyk../..kyyk../..kook../.kttttk./kctttttk/kctttttk/kkkkkkkk',
'help':'..kkkk../.kbbbbk./kbwwwbbk/kbbbbwbk/kbbwwbbk/kbbbbbbk/.kbwwbk./..kkkk..',
'music':'.....kkk/..kkkbbk/..kbbkkk/..kkkk.k/..k..kkk/.kk..kkk/kkk...../kk......',
'globe':'..kkkk../.kcccbk./kctgbbgk/kggbbggk/kbbggbbk/kbbgbtnk/.kbbbnk./..kkkk..',
'star':'...y..../...yy.../yyyoyyyy/.yyyyyy./..yyyy../..yyyy../.yy..yy./.y....y.',
'lock':'..kkkk../.kw..sk./.kw..sk./kkkkkkkk/kyykkkyk/kyyykyyk/kyyykyok/kkkkkkkk',
'add':'...gg.../...gg.../...gg.../gggggggg/gggggggg/...gg.../...gg.../...gg...',
'arrow':'......../....g.../....gg../ggggggg./gggggggg/....ggg./....gg../....g...'}
micro={k:bytes(dict(zip('kmgonptsdrl ybf cw.'.replace(' ',''),list(range(17))))[x] for x in s.replace('/','')) for k,s in micro.items()}
assert all(len(a)==64 for a in micro.values())
marks={
'check':'...g ..g. g.g. .g..','cross':'r..r .rr. .rr. r..r','add':'.gg. gggg gggg .gg.',
'net':'.tt. .kk. k..k t..t','play':'g... ggg. ggg. g...','pause':'b..b b..b b..b b..b',
'pen':'..yr .yo. yo.. k...','lock':'.kk. k..k oooo oyoo','right':'..g. gggg ..g. ....',
'globe':'.bb. bgbb bbgb .bb.','key':'oo.. oo.. ..o. ..oo','warning':'..k. .yky yyky yyky',
'save':'bkbb bbbb bwwb bkkb','down':'.bb. .bb. bbbb .bb.','gear':'.oo. okko okko .oo.',
'up':'.gg. gggg .gg. .gg.','music':'.ttt .t.t tt.t t.tt','score':'..tt ..t. ttt. tt..',
'search':'kkk. kck. kkk. ...o','star':'.yy. yyyy .yy. y..y','clock':'.kk. k.tk k.tt .kk.',
'folder':'oo.. yyyy yyyy oooo','file':'kkk. k.sk k..k kkkk','photo':'cccc cccc .gg. gggg'}
marks={k:bytes(dict(zip('kmgonptsdrl ybf cw.'.replace(' ',''),list(range(17))))[x] for x in s.replace(' ','')) for k,s in marks.items()}
micro_alias=dict(network='net',drive='disk',question='help',print='printer',pencil='pen',edit='pen',right='arrow',command='terminal',configuration='control',settings='gear',web='globe',save='floppy',camera='camera',close='cross')
@lru_cache(maxsize=1800)
def draw(name,n):
 a=Canvas(n)
 if '+' in name:
  base,mark=name.split('+')
  if n<12:
   a.d[:]=draw(base,n)
   size=max(4,n//2)
   # Remove the background behind the tiny badge, retaining the silhouette.
   a.span(n-size-1,n-size-1,n-1,n-1,W)
   b=draw(mark,8)
   for y in range(size):
    for x in range(size):
     patch=[b[8*yy+xx] for yy in range(y*8//size,(y+1)*8//size) for xx in range(x*8//size,(x+1)*8//size)]
     c=next((v for v in patch if v not in (X,W,K,S,D)),min(patch))
     if mark in marks:c=marks[mark][(y*4//size)*4+(x*4//size)]
     if c!=X:a.d[(n-size+y)*n+n-size+x]=c
  else:
   if n<20:
    w=n-2;b=draw(base,w)
    for y in range(w):a.d[y*n:y*n+w]=b[y*w:(y+1)*w]
   else:a.d[:]=draw(base,n)
   a.stamp(mark,14 if n<24 else 15,14 if n<24 else 15,18)
  return bytes(a.d)
 mk=micro_alias.get(name,name)
 if 13<=n<=18 and name in ('cabinet','terminal','programs','recorder'):
  # At 16 pixels preserve a one-dot outline and leave a full pixel between controls.
  def block(x,y,r,b,c):
   a.span(round(x*n/16),round(y*n/16),round((r+1)*n/16)-1,round((b+1)*n/16)-1,c)
  if name=='cabinet':
   block(1,4,12,14,K);block(2,3,13,3,K);block(3,2,14,2,K);block(4,1,14,1,K)
   block(12,3,14,12,K);block(12,13,13,13,K)
   block(4,2,13,2,C);block(3,3,11,3,C);block(12,4,13,11,T);block(12,12,12,12,T)
   for y in (5,10):
    block(2,y,10,y+3,Y);block(2,y,10,y,W);block(4,y+1,8,y+2,K);block(5,y+1,7,y+1,S);block(2,y+3,10,y+3,O)
  elif name=='terminal':
   block(4,13,11,14,K);block(6,11,9,13,K);block(7,12,8,13,D)
   block(0,1,15,11,K);block(1,2,14,10,S);block(2,3,13,9,K)
   for j in range(5):block(4+min(j,4-j),4+j,4+min(j,4-j),4+j,C)
   block(8,8,11,8,W);block(12,10,13,10,G)
  elif name=='programs':
   block(1,1,14,14,K);block(2,2,13,13,W);block(2,2,13,4,N);block(3,3,5,3,C);block(12,3,12,3,W)
   for j,c in enumerate([T,R,O,B,G,P]):
    x=3+j%3*4;y=6+j//3*4;block(x,y,x+1,y+1,c);block(x,y+2,x+2,y+2,K);block(x+2,y,x+2,y+1,K)
  else:
   block(0,2,15,13,K);block(1,3,14,12,S);block(2,4,13,9,T)
   for x in (3,9):block(x,5,x+3,8,W);block(x+1,6,x+2,7,K)
   block(3,11,8,11,K);block(11,11,13,11,R)
  return bytes(a.d)
 if n<13 and mk in micro:
  return bytes(micro[mk][(y*8//n)*8+x*8//n] for y in range(n) for x in range(n))
 if not(a.face(name) or a.other(name)):a.media(name)
 return bytes(a.d)
