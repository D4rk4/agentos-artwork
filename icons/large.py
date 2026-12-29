"""High-resolution redraws. All texture is on the physical output grid."""
from atlas_base import *
from atlas_base import Canvas as Grid, draw as original
class Detail(Grid):
 def fine_line(self,c,*xy):self.line(c,*xy,w=.35)
 def label(self,st,c,x,y,w,h):
  # Limit digit width so that a single numeral cannot stretch to fill its panel.
  m=4*len(st)-1
  width=max(1,(self.pt(x+w-1)-self.pt(x)+1)//m)
  height=max(1,(self.pt(y+h-1)-self.pt(y)+1)//5)
  width=min(width,height+1 if height>1 else 1);height=min(height,width+1)
  a=(self.pt(x)+self.pt(x+w-1)+1-width*m)//2
  b=(self.pt(y)+self.pt(y+h-1)+1-height*5)//2
  for t in st:
   for row,num in enumerate(letters[t]):
    for col in range(3):
     if int(num)&(4>>col):self.span(a+col*width,b+row*height,a+(col+1)*width-1,b+(row+1)*height-1,c)
   a+=width*4
 def bolt(self,x,y):
  if self.n<64:return
  a=self.pt(x);b=self.pt(y);t=max(1,self.n//56)
  self.span(a-t,b-t,a+t,b+t,D);self.span(a-t,b+t,a+t,b+t,W)
  self.span(a-t+1,b,a+t-1,b,K)
 def bevel(self,x,y,r,b,c=S,hi=W,lo=D):
  if r-x<5 or b-y<5:return super().bevel(x,y,r,b,c,hi,lo)
  self.box(x,y,r,b,c,K)
  f=self.fine_line
  width=max(1,self.n//32);z=32/self.n
  for i in range(width):
   h=z*(width+i-.25)
   self.line(hi,x+h,b-h,x+h,y+h,r-h,y+h,w=.25)
   self.line(lo,x+h,b-h,r-h,b-h,r-h,y+h,w=.25)
  if r-x>=12 and b-y>9 and self.n>=64:
   f(hi,x+2.25,b-2.25,x+2.25,y+2.25,r-2.25,y+2.25)
   f(lo,x+2.25,b-2.25,r-2.25,b-2.25,r-2.25,y+2.25)
 def paper(self,x=5,y=1,r=26,b=30,color=W):
  super().paper(x,y,r,b,color)
  f=self.fine_line
  f(S,x+2,y+2,x+2,b-2,r-2,b-2)
  f(D,r-6,y+8,r-2,y+8)
  f(W,r-5.8,y+3,r-5.8,y+6,r-3,y+6)
 def stamp(self,name,x=14,y=14,w=18,rim=True):
  a=self.pt(x);b=self.pt(y);size=min(self.n-a,self.n-b,max(5,round(w*self.n/32)))
  data=large(name,size) if size>=44 else original(name,size)
  t=max(1,self.n//50)
  for border in ([True,False] if rim else [False]):
   for j,c in enumerate(data):
    if c==X:continue
    u=a+j%size;v=b+j//size
    if border:self.span(u-t,v-t,u+t,v+t,W)
    else:self.d[v*self.n+u]=c
 def screen(self,term=False):
  p=self.poly;l=self.line;q=self.box;f=self.fine_line;v=self.bevel
  p(D,5,27,9,24,23,24,27,27,27,29,5,29)
  q(6,27,26,27,S);f(W,8,26,24,26);v(10,21,21,26)
  q(12,24,19,25,D);f(K,12,24,19,24)
  v(1,2,30,23)
  q(3,4,28,19,D);f(W,3,19.5,28,19.5,28,4)
  q(4,5,27,18,K)
  if term:
   f(T,5,6,26,6);f(T,5,17,26,17)
   self.label('A',C,6,8,4,6);self.label('>',C,10,8,4,6)
   q(15,13,19,14,W)
   if self.n>=72:
    for x in [6,9,13,22]:f(T,x,15.5,x+1.6,15.5)
  else:
   q(5,6,26,17,N)
   self.oval(7,7,10,10,Y,None)
   p(T,5,16,13,8,18,13,23,8,26,11,26,17,5,17,e=None)
   l(C,5,16,13,8,17,12,22,8)
   p(W,10,11,13,8,15,10,13,9,e=None)
   p(G,7,17,13,14,18,15,24,12,26,12,26,17,e=None)
   f(L,10,16,13,14,18,15,23,13)
   f(C,5,17,18,17)
  for x in range(5,13,2):f(D,x,20.5,x,21.5);f(W,x+.45,20.5,x+.45,21.5)
  f(N,16,21,19,21);q(23,20,26,21,K);q(24,20.3,25.5,20.8,L)
 def folder(self,opened=False):
  super().folder(opened)
  f=self.fine_line;l=self.line;q=self.box;p=self.poly
  f(W,4,5.5,11,5.5,13,7.5);f(M,16,8.5,27,8.5)
  if opened:
   f(T,6,10.5,14,10.5);f(D,6,12,20,12)
   f(O,7,15,26,15);f(W,3.8,24,6.6,15)
   f(M,5,26,25,26);q(8,17,16,20,W,O);f(T,9,18.3,14,18.3)
  else:
   q(3,12,27,24,Y);q(4,13,15,17,W,O)
   f(T,5,14.4,11,14.4);f(D,5,15.7,13,15.7)
   l(W,3,24,3,12,27,12,w=.5)
   f(O,4,24,27,24,27,14);f(M,5,26.5,29,26.5)
   for i in [0,2,4]:f(O,20+i,23,25,18+i)
 def glass(self):
  super().glass()
  self.fine_line(W,5,10,6,7,9,5,13,5)
  self.fine_line(T,7,16,16,7);self.fine_line(W,9,16,16,9)
  for j in (20,22,24,26):self.fine_line(M,j-1,j+1,j+1,j-1)
 def face2(self,k):
  f=self.fine_line;q=self.box;o=self.oval;l=self.line;u=self.label;p=self.poly;v=self.bevel
  if k=='clock':
   o(2,2,30,30,K);o(1,1,29,29,T);o(2.2,2.2,27.8,27.8,C,None)
   o(3,3,27,27,N,None);o(3.8,3.8,26.2,26.2,W,None)
   for i in range(60):
    angle=math.pi*i/30
    def pos(r):return (15+r*math.sin(angle),15-r*math.cos(angle))
    if i%5 and self.n<64:continue
    l(N if i%5==0 else D,*pos(9 if i%5==0 else 10),*pos(10.55),w=.7 if i%5==0 else .25)
   if self.n>=72:
    for t,x,y in [('12',15,8.3),('3',22,15),('6',15,22),('9',8,15)]:
     u(t,N,x-2.35,y-1.6,5.5,3.8)
   l(S,10,12,15.6,16,20.5,10,w=.8)
   l(K,10,11.4,15,15,20.2,9,w=1.25)
   l(R,13.8,13.5,20.3,21.8,w=.6);o(13.8,13.8,16.2,16.2,Y)
   return
  if k=='calculator':
   v(4,1,27,30);q(6,3,25,10,D);q(6.6,3.7,24.5,9.5,K);q(7,4,24,9,N)
   u('12345' if self.n>=80 else '042',C,8,4.4,16,5.5)
   f(T,8,8.8,23,8.8);f(W,6,10.4,25,10.4)
   for x in range(7,24,2):f(D,x,11.3,x+1,11.3)
   for j,ch in enumerate('789+456-123+0-2-'):
    x=6.2+j%4*4.85;y=12.4+j//4*3.95
    q(x,y,x+3.8,y+3.25,K)
    c=(R if j==3 else T) if j%4==3 else W
    q(x+.45,y+.42,x+3.3,y+2.72,c)
    f(D,x+.6,y+2.9,x+3.1,y+2.9)
    if self.n>=64:
     if j==13:q(x+1.6,y+1.8,x+2,y+2,K)
     elif j==14:
      for yy in [1.2,2]:f(N,x+1,y+yy,x+2.75,y+yy)
     elif j==15:f(W,x+1,y+1.5,x+2.5,y+1.5)
     else:u(ch,K if c==W else W,x+1,y+.8,2.4,2.5)
   return
  if k=='cabinet':
   p(T,2,7,9,2,30,2,30,24,24,29,2,29);p(C,2,7,9,2,30,2,24,7)
   f(W,5,6,10,3,27,3);f(T,6,6,23,6,26,3.7)
   f(N,25.5,8,25.5,26,29,23);f(C,25,8,29,5)
   for z in range(4):f(N,26,11+z*2,28,9.5+z*2)
   v(2,7,24,29,T,C,N)
   for y in (9,18.5):
    q(3.5,y,22.5,y+9,K);v(4,y+.2,22,y+8.5,Y,W,O)
    q(9,y+1.3,17,y+4.4,O);q(9.4,y+1.7,16.6,y+4,W)
    f(N,10,y+2.8,14.5,y+2.8)
    q(8,y+5,18,y+7,K);q(9,y+5.25,17,y+6.05,W)
    f(D,9,y+6.4,17,y+6.4)
    for x in (6,20):self.bolt(x,y+5)
   return
  if k=='notepad':
   v(5,4,27,30,T,C,N)
   q(4,5,25.7,28.5,S,K);q(3,3,25,27,W,K);q(4,4,24,9,T)
   f(C,4,8.5,24,8.5);f(R,7,10,7,26)
   for x in [5,9,13,17,21]:
    o(x,5,x+2.6,7.5,K);q(x+.4,1,x+2.1,6.4,S,K);f(W,x+1,1.8,x+1,5.7)
   for j in range(6):
    y=11+j*2.5;f(S,4.3,y+1,23,y+1)
    if j in [0,1,3,4]:
     f(N,9,y,13+(j%3),y);f(N,15+j%3,y,21-j%2,y)
   p(S,20,26.6,24.6,22,24.6,26.6,e=D)
   return
  if k=='calendar':
   v(2,4,29,29);q(4,6,27,27,W);q(3,5,28,11,M);q(4,6,27,10,R)
   for x in (6,22):
    o(x,6,x+3,9,M);q(x+.5,1.4,x+2.8,7.8,S,K);f(W,x+1.25,2,x+1.25,7)
   u('MON',W,10,6.5,12,4);u('17',N,7,12.5,17,11)
   for j in range(7):q(5+j*3,24.4,7+j*3,25.5,R if j>4 else D)
   f(D,5,27.5,26,27.5);return
  if k=='control':
   v(1,3,30,28)
   for x in [3.7,27.3]:
    for y in [5.4,25.6]:self.bolt(x,y)
   for j,(y,x,c) in enumerate([(9,10,R),(15,21,T),(21,14,B)]):
    q(5,y,26,y+1.3,K);f(W,5,y+1.5,26,y+1.5)
    for i in range(11):
     t=5+i*2.1;f(D,t,y-(1.4 if i%5==0 else 1),t,y-.45)
    q(x-2,y-1.8,x+2.5,y+3,K);q(x-1.6,y-1.4,x+1.65,y+2.2,c)
    f(W,x-1.5,y+1.5,x-1.5,y-1.3,x+1.2,y-1.3);f(W,x,y-1,x,y+1.7)
   return
  if k=='recorder':
   v(1,5,30,26);q(3,7,28,20,N,K);q(4,8,27,19,T)
   for x in (10,21):
    o(x-4.9,8.5,x+4.9,18.5,W);o(x-3.8,9.6,x+3.8,17.4,S,None)
    for i in range(5):
     t=2*math.pi*i/5;u0=x+math.sin(t)*2.65;v0=13.5+math.cos(t)*2.65
     o(u0-.78,v0-.78,u0+.78,v0+.78,N,None)
    o(x-1,12.5,x+1,14.5,K)
   f(K,9,18.7,22,18.7)
   for i in range(4):q(4+i*4,21,7+i*4,24,K);q(4.5+i*4,21.5,6.5+i*4,22.5,W if i!=1 else C)
   o(22,20.5,26,24.5,R);f(W,23,22,24,21.5)
   return
  if k=='charmap':
   v(1,2,30,29)
   for j,t in enumerate('A7?ZB4+X3'):
    x=3+j%3*8.7;y=4+j//3*7.9
    q(x,y,x+8.5,y+7.7,N if not j else W,D)
    u(t,Y if not j else K,x+2,y+1.5,5,5.5)
   return
  if not (self.face(k) or self.other(k)):self.media(k)
  if k in ['programs','window','group','run','taskbar','tasklist','tasks','classic','samewindow','properties']:
   y=10 if k=='group' else 6
   for yy in [y+.5,y+1.5]:
    f(B,11,yy,22,yy)
   f(W,13,y+1,19,y+1)
   if k=='group':
    for x in [6,14,22]:f(N,x,23,x+3,23)
   if k=='programs':
    for j in range(6):
     x=6+7*(j%3);y=14+6*(j//3);f(D,x,y+4.7,x+4,y+4.7);f(K,x+2,y+2,x+3,y+3)
  elif k in ['printer','print','printfile','netprint','fax','netfax']:
   q(8,2,23,9,W)
   for j in range(4):
    y=3+j*1.65;f(T if j==0 else D,10,y,20-(j%2)*3,y)
   for x in range(10,21,2):f(D,x,12,x-1,14)
   f(W,4,14.3,27,14.3)
   for x in range(5,14,2):f(K,x,17,x+1,17)
   q(16,16.5,20,18,N);f(C,17,17,19,17)
   f(D,10,27.5,20,27.5)
  elif k in ('contacts','book'):
   for x in (6,8):f(N,x,4,x,22);f(C,x+.4,4,x+.4,22)
   f(D,10,26.5,24,26.5)
   if k=='contacts':
    p(O,13,9,14,6,18,6,20,9,17,7.5,14,9,e=None)
    q(15,10,15.4,10.4,K);q(18,10,18.4,10.4,K)
    p(R,15,15,18,15,17,16,18,20,15,20,16,16,e=M)
    f(C,12,23,22,23)
  elif k in ['paint','palette']:
   for x,y in [(5,16),(9,10),(17,10),(7,22)]:f(W,x-1,y,x,y-1)
   f(W,3,13,5,9,9,7);f(O,5,24,11,27,18,26)
   if k=='paint':
    p(S,16,16,19,12,23,15,20,19)
    f(W,17,16,20,13);f(D,18,17,21,14)
    f(N,13,25,17,21);f(W,11,26,13,23)
  elif k in ('clipboard','paste'):
   for y in [13,18,23]:
    f(S,9,y+2,22,y+2);f(N,16,y-1,22,y-1)
   o(14,3,17,6,D);f(W,13,7,18,7)
  elif k in ('write','sysedit','pif'):
   if k=='write':
    q(6,5,15,15,W)
    for j,line in enumerate(('10001','10001','10001','10101','10101','10101','01010')):
     for i,z in enumerate(line):
      if z=='1':q(6.6+1.6*i,5.5+1.35*j,7.8+1.6*i,6.5+1.35*j,N)
   for y in (16,20,24):f(S,6,y,12,y)
  elif k in ('package',):
   f(W,3,9,8,10);f(M,4,23,7,24);f(Y,20,13,27,9)
   for x in [21,22,23,25,26]:f(K,x,22-(x-21)/2,x,24-(x-21)/2)
   f(O,12,9,20,4.6);f(D,11,13,11,25)
  elif k=='solitaire':
   q(12,8,16,13,W);q(24,24,28,29,W);u('A',K,12,8,4,5);u('A',R,24,24,4,5)
   f(D,12,29,27,29);f(S,27.5,9,27.5,28)
  elif k=='mine':
   o(10,9,15,13,W,None);f(W,16,8,20,10);o(18,18,23,23,R);q(19,19,20,20,W)
   for i in range(8):
    a=2*math.pi*i/8;x=16+13*math.cos(a);y=16+13*math.sin(a);o(x-1,y-1,x+1,y+1,D)
  elif k=='warning':
   f(M,5,26,26,26);f(O,18,11,18,19);f(W,10,14,15,5)
  elif k in ('gear','settings'):
   for i in range(8):
    angle=math.pi*(i+.1)/4
    x=15.5+9*math.sin(angle);y=15.5+9*math.cos(angle)
    o(x-.85,y-.85,x+.85,y+.85,O if k=='gear' else D,None)
    q(x-.45,y-.45,x-.25,y-.25,W)
   f(W,9,10,12,8,17,7)
  elif k in ('home',):
   f(M,5,14,15,4,26,14);f(O,7,16,15,9,25,17)
   q(10.3,18,10.6,22,N);f(N,9,20,12,20)
   f(W,17,24,17,17,21,17);f(N,18,25,21,25)
   o(14,11,16,13,C);f(D,6,27,15,27)
  elif k in ('globe','web','browser'):
   if k=='globe':
    for i in range(75):
     a=math.pi*i/74
     for r in [-7,7]:
      x=self.pt(15.5+r*math.sin(a));y=self.pt(15.5+12*math.cos(a))
      if self.d[self.n*y+x]==B:self.span(x,y,x,y,C)
    for y in [10,16,22]:
     for x in range(self.pt(5),self.pt(26)):
      j=self.pt(y)+int((self.pt(15)-x)**2*2/self.n/self.n*8)
      if self.d[j*self.n+x]==B:self.span(x,j,x,j,C)
   f(W,6,10,8,7,12,5)
  elif k in ('user','users'):
   for x,y in ([(8,6)] if k=='user' else [(1,3),(15,9)]):
    q(x+6,y+5,x+6.6,y+5.7,K);q(x+9,y+5,x+9.6,y+5.7,K)
    f(O,x+7,y+8,x+9,y+8)
    p(W,x+4,y+11,x+7,y+12,x+11,y+11,x+8,y+15,e=None)
    p(M,x+7,y+13,x+9,y+13,x+8,y+18,e=None)
  elif k in ('network','net'):
   for x,y in [(1,20),(18,20),(10,2)]:
    f(T,x+3,y+5,x+6,y+3,x+8,y+5)
    f(K,x+4,y+7,x+7,y+7)
    q(x+10,y+7,x+10.5,y+7.5,L)
  elif k in ('music','score'):
   f(W,4,23,7,21);f(W,20,19,23,17);f(C,10,11,25,7)
  elif k in ('photo','photos','slideshow'):
   p(W,10,15,13,12,16,15,13,14,e=None)
   f(W,8,10,10,10);f(W,9,9,12,9);f(T,8,20,13,19,19,21,25,20)
  elif k in ('camera','camcorder','video'):
   if k=='camera':
    o(12,14,19,21,B,N);o(13.5,15,17.5,19,N);o(13,15,15,17,C,None);q(7,6,9,7,K)
    for i in (4,5,6,24,25,26,27):f(D,i,16,i,21)
   else:f(C,24,15,28,12);f(W,5,15,15,15)
  elif k in ('bin','trash','full'):
   f(K,9,27,22,27);f(W,9,26.5,22,26.5)
   if k=='full':f(N,9,7,15,9);f(R,18,5,21,8)
   else:f(C,5,8,26,8)
  elif k in ('disk','drive','removable','optical','zipdrive','jaz','scanner'):
   if k in ('drive','disk'):
    for x in [15,16,18,20,21,22]:f(K,x,12.2,x,13)
    for x,y in [(6,15),(10,9),(23,9),(26,15)]:self.bolt(x,y)
   for x in range(6,20,2):f(D,x,22.3,x+1,22.3)
  elif k in ['floppy','save']:
   q(11,5,14,10,D);f(W,12,5,12,9)
   f(N,8,17,20,17);f(R,21,20,21,28)
   for x in [4.5,26.5]:q(x,25,x+1,27,K)
  elif k in ['mail']:
   for j in range(7):
    f(R,3+j*4,25,4+j*4,25);f(N,4+j*4,25,5+j*4,25)
   o(14,16,17,19,M,None);f(W,14,16,15,16)
  elif k in ('file','config','text','richtext','font','truetype','type1'):
   f(T,8,7,13,7);f(S,8,8,16,8)
   if k=='file':
    for i in range(3):f(S,9,22+2*i,19-2*i,22+2*i)
  elif k in ('cd','cdrom','dvd','cdrom','cdr','cdrw','dvdram','dvdr','dvdrom','dvdrw'):
   for i in range(220):
    t=i*.0285
    for r in [6,10,11]:
     x=self.pt(15.5+math.cos(t)*r);y=self.pt(15.5+math.sin(t)*r)
     if y<self.pt(19) or k=='cd':self.span(x,y,x,y,W if i%20>8 else D)
 def finish(self):
  # Directional edge treatment, one physical pixel, no filtered colours.
  if self.n<48:return
  lights={T:C,S:W,B:C,N:B,M:R,O:Y,G:L,D:S,P:F}
  shades={C:T,S:D,Y:O,T:N,R:M,B:N,G:K,L:G,W:S,F:P}
  n=self.n;d=self.d;old=bytes(d)
  for j in range(n+1,n*n-n-1):
   c=old[j]
   if c in (X,K) or old[j-1]==X or old[j+1]==X:continue
   if old[j-n]==K and c==old[j+n] and old[j+1]==c==old[j-1]:d[j]=lights.get(c,c)
   elif old[j+n]==K and old[j-n]==c and old[j+1]==c==old[j-1]:d[j]=shades.get(c,c)
   elif old[j+1]==K and old[j-1]==c and old[j-n]==c==old[j+n]:d[j]=shades.get(c,c)
@lru_cache(maxsize=1300)
def large(name,n):
 a=Detail(n)
 if '+' in name:
  base,mark=name.split('+')
  a.d[:]=large(base,n)
  a.stamp(mark,15,15,17)
 else:
  a.face2(name)
  a.finish()
 return bytes(a.d)
