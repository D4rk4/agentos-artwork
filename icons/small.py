"""Hand-set miniatures. Dots are the AND mask; letters denote VGA indices."""
from atlas_base import *
from atlas_base import draw as original
code={c:i for i,c in enumerate('kmgonptsdrlybfcw.')}
def mask(s):
 a=s.split();assert len(a)==len(a[0]) and all(len(r)==len(a) for r in a),s
 return bytes(code[c] for c in ''.join(a))
m8={}
def mini(key,rows):
 for k in key.split():m8[k]=mask(rows)
mini('group','...kkk.. .kkccck. .kwwwwkk kkkkkkkk kctbbbbk kwrwgwsk kwkwkwsk kkkkkkkk')
mini('programs','kkkkkkkk kccnnnwk kkkkkkkk kwtwrwyk kwwwwwwk kwbwgwtk kssssssk kkkkkkkk')
mini('notepad','.k.k.k.. kckckckk kttttttk kwwwwwwk kwbbbbwk kwwwwwwk kwbbwwsk kkkkkkkk')
mini('calculator','.kkkkkk. .kccctk. .kkkkkk. .kwkwrk. .kkkkkk. .kwkwsk. .ksksck. .kkkkkk.')
mini('clock','..kkkk.. .kwwwwk. kwwkwwwk kwwkwkwk kwwkkwwk kwwwrwsk .kwwssk. ..kkkk..')
mini('computer','kkkkkkkk knnnnnnk knnntcck kncccttk kttttttk kssssslk .kkddkk. ..kkkk..')
mini('terminal','kkkkkkkk kcbbbbnk kkckkkkk kkkckkkk kkckwwkk kssssslk .kkddkk. ..kkkk..')
mini('command','kkkkkkkk kcbbbbnk kkckkkkk kkkckkkk kkckwwkk kssssslk .kkddkk. ..kkkk..')
mini('control','kkkkkkkk kwssssdk kdrddssk kwsssssk ksddgtkk kwsssssk ksdbdddk kkkkkkkk')
mini('cabinet','..kkkkkk .kcccctk kkkkkktk kywwyktk kkkkkktk kywwyktk kyoookk. kkkkkk..')
mini('calendar','.k....k. krkrrkrk krrrrrrk kwwwwwwk kwkkkkwk kwwwkwwk kwwkwwsk kkkkkkkk')
mini('contacts','.kkkkkk. .kctttkr .ktyytkr .ktyytkc .kttttkc .kwwwtky .ktddtky .kkkkkk.')
mini('charmap','kkkkkkkk kwwwwwwk kwwkkwwk kwkwwkwk kwkkkkwk kwkwwkwk kwkwwkwk kkkkkkkk')
mini('clipboard','.kkkkkk. kossssok kkkkkkkk kywggwyk kywwwwyk kywggwyk kywwwwok kkkkkkkk')
mini('paste','.kkkkkk. kossssok kkkkkkkk kywggwyk kywwwwyk kywggwyk kywwwwok kkkkkkkk')
mini('paint','......kk ..kkkkyk .kyryyk. kywkybk. kgytyyk. kytkyk.. .kyyk... ..kk....')
mini('write','kkkkk... kwwwwk.. kwbwwsk. kwwwwwkr kwbbwrky kwwwkyk. kwskyk.. kkkk....')
mini('sysedit','kkkkk... kwwwwk.. kwttwwk. kwwwkkk. kwtkyyyk kwwkykyk kwskyyyk kkkkkkk.')
mini('warning','...kk... ..kyyk.. ..kkyk.. .kykyyk. .kykyyk. kyyyyyyk kyykyyyk kkkkkkkk')
mini('recorder','........ kkkkkkkk kwwttwwk kwkttkwk kwwttwwk kssssssk kdddsrrk kkkkkkkk')
mini('printer','..kkkk.. ..kwwk.. .kkwwkk. kwsssslk kkkkkkkk kkwwwwkk .kwsswk. .kkkkkk.')
mini('print','..kkkk.. ..kwwk.. .kkwwkk. kwsssslk kkkkkkkk kkwwwwkk .kwsswk. .kkkkkk.')
mini('package','..kkkk.. .kyywokk kyywyykk kkkwokkk kyywykok kyywykok koowokkk .kkkkk..')
mini('pif','kkkkk... kwwwsk.. kwtwwsk. kwkkkkkk kwkccnbk kwkwwwwk kwkwwwwk kkkkkkkk')
mini('solitaire','..kkk... .kwwk... kwrkkkkk krrkwkwk .kwkkkkk .kwkwkwk ..kkwwwk ...kkkkk')
mini('mine','...k..k. .k.kkk.. ..kskk.. kkswkkk. .kkkkkkk ..kkrk.. .kkk.kk. k..k....')
mini('folder','........ .kkk.... kywykkk. kyyyyyyk kwwwwwyk kyyyyyyk kyyyyyok kkkkkkkk')
mini('open','........ .kkk.... kyyykkk. kwwwwwkk kwkkkkkk kkyyyyyk kyyyyyok kkkkkkk.')
mini('archive','.kkk.... kywykkk. kyynyyyk kwwwnwwk kyynyyyk kyywnyyk kyynyyok kkkkkkkk')
mini('file','.kkkk... .kwwkk.. .kwwksk. .kwwwwk. .kwwwwk. .kwwwwk. .kwwwsk. .kkkkkk.')
mini('richtext','.kkkk... .kwwkk.. .kbbksk. .kbbwwk. .kwwwsk. .ktttwk. .kwwwwk. .kkkkkk.')
mini('text','.kkkk... .kwwkk.. .kwwksk. .kwwwwk. .kdddwk. .kwwwwk. .kddwwk. .kkkkkk.')
mini('window','........ kkkkkkkk kccnnnwk kkkkkkkk kwtwwwsk kwtwwwsk kwtwwwsk kkkkkkkk')
mini('disk','..kkkk.. .kwwwwk. ksssssdk kkkkkkkk kwsddssk kkssslsk kkkkkkkk ........')
mini('drive','..kkkk.. .kwwwwk. ksssssdk kkkkkkkk kwsddssk kkssslsk kkkkkkkk ........')
mini('floppy','kkkkkkk. knwkdwnk knwkdwnk knnnnnnk knwwwwnk knttttnk knwwwwnk kkkkkkkk')
mini('save','kkkkkkk. knwkdwnk knwkdwnk knnnnnnk knwwwwnk knttttnk knwwwwnk kkkkkkkk')
mini('bin','..kkkk.. .kctttk. kkkkkkkk .kwssdk. .kwdsdk. .kwdsdk. .ksssdk. ..kkkk..')
mini('trash','..kkkk.. .kctttk. kkkkkkkk .kwssdk. .kwdsdk. .kwdsdk. .ksssdk. ..kkkk..')
mini('full','..kwk.rk .kwyykk. kttttttk .kwssdk. .kwdsdk. .kwdsdk. .ksssdk. ..kkkk..')
mini('globe','..kkkk.. .kccbbk. kcglbbtk kggbbggk kbbggbbk kbbgbbnk .kbbbnk. ..kkkk..')
mini('web','..kkkk.. .kccbbk. kcglbbtk kggbbggk kbbggbbk kbbgbbnk .kbbbnk. ..kkkk..')
mini('network','..kkkk.. ..kcck.. ..kkkk.. ...k.... .kkkkkk. kkk..kkk kck..kck kkk..kkk')
mini('net','..kkkk.. ..kcck.. ..kkkk.. ...k.... .kkkkkk. kkk..kkk kck..kck kkk..kkk')
mini('user','..kkkk.. ..kyyk.. ..kyyk.. ..kook.. .kctttk. kctttttk ktttttnk kkkkkkkk')
mini('users','.kkk.... .kyk.kkk .kkk.kyk ktttkkkk ktttkbbk kkkkbbbk ...kbbbk ...kkkkk')
mini('mail','........ kkkkkkkk kwsssswk kwksskwk kwwrrwwk kwdwwdwk kwwwwwwk kkkkkkkk')
mini('search','.kkkk... kcwwck.. kcwtck.. kcttck.. kccctk.. .kkkkkk. .....kyk ......kk')
mini('gear','...kk... .kkyykk. .kyyyyk. kyykkyyk kyykkyyk .kyyyyk. .kkyykk. ...kk...')
mini('settings','...kk... .kkyykk. .kyyyyk. kyykkyyk kyykkyyk .kyyyyk. .kkyykk. ...kk...')
mini('key','.kkk.... kyyyk... kykyk... kyyyk... .kkkyk.. ....kyk. ....kkyk ......kk')
mini('home','...kk... ..krrk.. .kryyrk. kryyyyrk kkkwwkkk .kytkyk. .kytkyk. .kkkkkk.')
mini('camera','..kkk... .ksssk.. kkkkkkkk kwwwwyrk ktkkkttk ktkcbktk kttkkttk kkkkkkkk')
mini('cd','..kkkk.. .kwccwk. kwssscwk kcs..ssk kss..syk kwcssywk .kwyywk. ..kkkk..')
mini('music','.....kkk ..kkkttk ..kttkkk ..kkkk.k ..k..kkk .kk..ktk ktk..kkk kkk.....')
mini('photo','........ kkkkkkkk kcccyyck kccgccck kcggcggk kggggggk kwwwwwwk kkkkkkkk')
mini('info','..kkkk.. .kbbbbk. kbbwwbbk kbbbbbbk kbbwwbbk kbbwwbbk .kbbbbk. ..kkkk..')
mini('help','..kkkk.. .kwwwbk. kbbbbwbk kbbwwbbk kbbwbbbk kbbbbbbk .kbwwbk. ..kkkk..')
mini('question','..kkkk.. .kwwwbk. kbbbbwbk kbbwwbbk kbbwbbbk kbbbbbbk .kbwwbk. ..kkkk..')
mini('star','...kk... ...kyk.. kkkyykkk kyyyyyyk .kyyyyk. ..kyyk.. .kykkyk. .kk..kk.')
mini('spark','...kk... ...kyk.. kkkyykkk kyyyyyyk .kyyyyk. ..kyyk.. .kykkyk. .kk..kk.')
mini('power','...rr... .rkrrkr. rkwrrwkr rkwrrwkr rkwwwwkr rkwwwwkr .rkkkkr. ..rrrr..')
mini('shutdown','...rr... .rkrrkr. rkwrrwkr rkwrrwkr rkwwwwkr rkwwwwkr .rkkkkr. ..rrrr..')
mini('film','kkkkkkkk kwccccwk knggggnk kwggggwk knnnnnnk kwccccwk knggggnk kkkkkkkk')
mini('mouse','....kk.. ...k.... ..kkkk.. .kwkssk. .kkkkkk. .kwssdk. .kwssdk. ..kkkk..')
mini('lock','..kkkk.. .kw..sk. .kw..sk. kkkkkkkk kyykkyyk kyykkyyk kyyyyyok kkkkkkkk')
mini('scissors','k......k .k....k. ..k..k.. ...kk... ..k..k.. kkk..kkk kck..kck kkk..kkk')
mini('cut','k......k .k....k. ..k..k.. ...kk... ..k..k.. kkk..kkk kck..kck kkk..kkk')
mini('speaker','....k... ...kk... kkkwk.k. ktswk..k ktswk..k kkkwk.k. ...kk... ....k...')
mini('volume','....k... ...kk... kkkwk.k. ktswk..k ktswk..k kkkwk.k. ...kk... ....k...')
mini('browser','..kkkk.. .kccbbk. kcbbbbbk kbyyyyyk kybbbbkk kybbbnk. .kyyyk.. ..kkk...')
mini('shield','...kk... .kkytkk. kyyytttk kyyytttk kyyytttk .kyyttk. ..kytk.. ...kk...')
mini('folder+check','.kkk.... kywykkk. kyyyyyyk kwwwwwww kyyywwwg kyywgwgw kyowwgww kkkkwwww')
mini('folder+cross','.kkk.... kywykkk. kyyyyyyk kwwwwwww kyywrwwr kyowwrrw kyowwrrw kkkwrwwr')
# A full five-by-five punctuation mark in the corner, without an opaque rectangular plate.
badges={}
def badge(k,r):
 for name in k.split():badges[name]=mask(r)
badge('check','....g ...gg g.gg. ggg.. .g...')
badge('cross','r...r .r.r. ..r.. .r.r. r...r')
badge('add','..g.. ..g.. ggggg ..g.. ..g..')
badge('net','..n.. ..n.. nnnnn n...n n...n')
badge('right move','..g.. ...g. ggggg ...g. ..g..')
badge('down download','..b.. ..b.. b.b.b .bbb. ..b..')
badge('up','..g.. .ggg. g.g.g ..g.. ..g..')
badge('pause','bb.bb bb.bb bb.bb bb.bb bb.bb')
badge('play','g.... ggg.. ggggg ggg.. g....')
badge('search','kkk.. kck.. kkk.. ...k. ....k')
badge('gear','..o.. .ooo. oo.oo .ooo. ..o..')
badge('star spark','..o.. ooooo .ooo. .o.o. o...o')
badge('pen','...kr ..kyk .kyk. kyk.. kk...')
badge('lock','.kkk. .k.k. ooooo ookoo ooooo')
badge('key','kkk.. kyk.. kkk.. ...k. ...kk')
badge('clock','.kkk. k.t.k k.ttk k...k .kkk.')
badge('globe','..bb. .bggb bbbgb bggbb .bb..')
badge('camera','.kk.. kkkkk kctck kctck kkkkk')
badge('text file','kkkk. k...k kbb.k k...k kkkkk')
badge('user','..o.. .oyo. ..o.. .ttt. ttttt')
badge('music','..ttt ..t.t ..t.t tt.tt tt...')
badge('help question','bbbb. ....b ..bb. ..... ..b..')
badge('warning','..r.. .rkr. .yky. rryrr rykyr')
badge('save','bssbb bssbb bbbbb b...b bbbbb')
badge('photo','bbbbb bccyb bcggb bgggb bbbbb')
badge('folder','oo... ooooo yyyyy yyyyy ooooo')
badge('window grid','nnnnn ncccn n...n n...n nnnnn')
badge('mail','ttttt tt.tt t.t.t t...t ttttt')
badge('share','..b.. ...b. .bbbb b..b. b.b..')
badge('power','..r.. r.r.r r.r.r r...r .rrr.')
badge('sync','.tttt tt... ..... ...gg gggg.')
def fit(b,m,n):
 return bytes(b[min(m-1,int((y+.5)*m/n))*m+min(m-1,int((x+.5)*m/n))] for y in range(n) for x in range(n))
def paint16(name):
 # Work directly in device pixels. No scaled outlines on narrow apertures.
 a=Canvas(16)
 def q(x,y,r,b,c):a.span(x,y,r,b,c)
 def dot(x,y,c):q(x,y,x,y,c)
 def ln(c,*pts):
  x,y=pts[:2]
  for u,v in zip(pts[2::2],pts[3::2]):
   m=max(1,abs(u-x),abs(v-y))
   for j in range(m+1):dot(x+round((u-x)*j/m),y+round((v-y)*j/m),c)
   x,y=u,v
 def frame(x,y,r,b,c):q(x,y,r,b,K);q(x+1,y+1,r-1,b-1,c)
 def glyph(x,y,rows,c):
  for j,row in enumerate(rows.split()):
   for i,z in enumerate(row):
    if z!='.':dot(x+i,y+j,c)
 def circle(x,y,r,c):
  for j in range(-r,r+1):
   w=int(math.sqrt((r+.32)**2-j*j));q(x-w,y+j,x+w,y+j,c)
 if name in ('search','key'):
  if name=='search':
   ln(K,8,7,15,14);ln(K,7,8,14,15);ln(O,8,8,14,14);ln(Y,9,8,14,13)
   circle(5,5,5,K);circle(5,5,4,T);circle(5,5,3,C);ln(W,3,5,4,3,6,3)
  else:
   ln(K,8,5,15,12,15,15,12,15,12,13,10,13,10,11,8,11,5,8)
   for i in range(6,14):q(i,i-1,i,i+1,Y)
   circle(5,5,5,K);circle(5,5,4,Y);circle(4,4,2,O);circle(4,4,1,X)
 elif name in ['file','text','richtext','sysedit','pif','write','notepad','config','clipboard','paste']:
  if name=='notepad':
   frame(3,3,14,15,T);frame(1,1,13,13,W);q(2,2,12,4,T);q(3,5,3,12,R)
   for x in (3,6,9,12):ln(K,x,0,x,2);dot(x,3,C)
   for y in [6,8,10]:q(5,y,9 if y==10 else 11,y,N)
  elif name in ['clipboard','paste']:
   frame(2,2,13,15,O);q(3,3,12,13,Y);q(4,4,11,13,W);frame(5,1,10,4,S)
   for y in [7,11]:ln(G,5,y,6,y+1,8,y-1);q(9,y,10,y,D)
  else:
   frame(2,0,13,15,W);q(10,0,13,3,X);ln(K,9,0,13,4,9,4,9,0);ln(S,10,2,10,3,11,3);q(3,14,12,14,S)
   if name not in ['file','write']:
    for y in [3,6,9,12]:q(4,y,7 if y==3 else 10,y,T if name!='text' else D)
   if name=='config':q(3,2,7,4,N);q(4,3,5,3,C)
   if name=='richtext':q(4,2,7,5,N);q(5,3,6,4,C)
   if name=='write':glyph(4,3,'#...# #...# #.#.# #.#.# .#.#.',N);q(4,10,8,10,D)
   if name in ('write','sysedit','pif','config'):
    symbol={'write':'pen','sysedit':'gear','pif':'window','config':'gear'}[name]
    overlay(a,m8.get(symbol,micro.get(symbol)),8)
 elif name=='group':
  frame(4,1,15,12,S);q(5,2,14,3,T);frame(2,3,13,13,W);q(3,4,12,5,N);frame(0,5,13,14,S);q(1,6,12,7,N);q(2,6,4,6,C);q(1,8,12,8,W)
  for x,c in [(2,R),(6,T),(10,B)]:q(x,10,x+1,11,c);q(x,12,x+1,12,K)
 elif name in ['computer','display','desktop','terminal','command']:
  frame(0,1,15,12,S);q(1,2,13,2,W);q(1,3,1,10,W);q(2,3,13,10,N);q(5,13,10,13,D);q(3,14,12,14,K);q(4,14,10,14,S);q(3,15,12,15,K);q(11,11,12,11,G)
  if name in ('terminal','command'):
   q(2,3,13,10,K);ln(C,4,4,6,6,4,8);q(8,8,11,8,W)
  elif name=='display':frame(3,4,12,9,T);q(5,5,10,7,C)
  elif name=='desktop':q(2,3,13,9,T);q(3,4,5,5,Y);q(3,7,5,8,W);q(2,10,12,10,S)
  else:
   q(4,4,5,5,Y);ln(C,2,9,6,6,9,8,13,4)
   for x in range(2,14):q(x,[10,10,9,8,7,8,9,9,8,7,6,5][x-2],x,10,T)
 elif name=='control':
  frame(0,1,15,14,S);ln(W,1,13,1,2,14,2)
  for y,x,c in ((4,5,R),(8,11,T),(12,7,B)):
   q(3,y,13,y,K);q(3,y+1,13,y+1,W);q(x-1,y-1,x+1,y+1,K);q(x-1,y-1,x,y,c);dot(x-1,y-1,W)
 elif name=='calculator':
  frame(2,0,13,15,S);q(3,1,12,1,W);q(3,2,12,5,N);glyph(5,2,'#.#.### ###.##. ..#.#.. ..#.###',C)
  for y in (7,10,13):
   for x in (4,7,10):
    q(x,y,x+1,y+1,K);q(x,y,x+1,y,R if y==7 and x==10 else T if x==10 else W)
 elif name in ['clock','history']:
  circle(8,8,7,K);circle(7,7,7,K);circle(7,7,6,T);circle(7,7,5,W)
  for x,y in [(3,7),(7,3),(7,11),(11,7)]:dot(x,y,D)
  ln(K,4,5,7,7,10,4);ln(R,7,7,9,10);dot(7,7,K)
  if name=='history':q(0,12,3,13,N);q(0,10,1,12,N)
 elif name=='calendar':
  frame(1,2,14,15,S);q(2,3,13,5,R);q(2,6,13,13,W)
  for x in [4,11]:q(x,0,x+1,4,K);q(x,1,x,3,W)
  glyph(4,7,'.#..### ##....# .#...#. .#..#.. ###.#..',N)
 elif name in ['contacts','book']:
  frame(2,1,13,14,T);q(3,2,3,12,C);q(4,2,4,12,N);q(4,12,12,13,W)
  for y,c in [(3,R),(6,Y),(9,C)]:q(13,y,14,y+2,K);q(13,y,13,y+1,c)
  if name=='contacts':circle(8,5,2,K);q(7,4,9,6,Y);q(7,8,10,10,W);q(6,9,11,10,W)
  else:q(6,4,11,8,Y);q(7,6,10,6,O)
 elif name=='charmap':
  frame(1,1,14,14,S);q(2,2,12,12,W);q(3,3,11,11,N)
  glyph(5,4,'.###. #...# #...# ##### #...# #...# #...#',Y)
 elif name=='warning':
  for y in range(1,15):
   x=7-(y-1)//2;q(x,y,15-x,y,K)
   if x<7 and y<14:q(x+1,y,14-x,y,Y)
  q(7,5,8,9,K);q(7,11,8,12,K)
 elif name in ['folder','open','archive','explorer','documents','pictures','movies','tunes','folder+check','folder+cross']:
  frame(0,2,7,7,O);q(1,3,6,4,Y);frame(0,4,15,13,Y);q(1,4,6,4,Y);q(1,5,14,5,O)
  q(1,6,14,6,W);q(1,7,1,11,W);q(2,12,14,12,O);q(14,7,14,12,O)
  if name in ['open','explorer']:
   frame(2,5,13,11,W)
   for y in range(7,15):
    x=3-(y-7)//3;q(x,y,x+12,y,K)
    if 7<y<14:q(x+1,y,x+11,y,W if y==8 else Y)
  if name in ['pictures','movies','tunes','explorer']:q(2,7,7,8,O);q(2,7,6,7,W)
  if name=='archive':
   q(7,5,9,12,K)
   for j in range(5,13):dot(7+j%2,j,S)
  if name not in ['folder','open','archive']:
   k={'explorer':'search','documents':'text','pictures':'photo','movies':'film','tunes':'music','folder+check':'check','folder+cross':'cross'}[name]
   overlay(a,m8.get(k,micro.get(k)),8)
 elif name in ['printer','print','printfile','netprint','fax','netfax']:
  frame(3,0,12,6,W);q(5,2,10,2,D);frame(0,5,15,12,S);q(1,6,14,6,W);q(2,9,13,11,K);q(11,7,13,7,G)
  frame(3,10,12,15,W);q(5,12,10,12,T);q(5,13,8,13,D)
  if 'fax' in name:frame(0,2,3,10,N);q(1,4,1,8,C)
  if name.startswith('net'):q(6,7,8,7,B)
  if name=='printfile':q(6,7,8,7,R)
 elif name=='recorder':
  frame(0,2,15,13,S);q(1,3,14,3,W);frame(1,4,14,10,T)
  for x in (5,10):circle(x,7,2,W);dot(x,7,K)
  q(3,11,8,11,K);q(11,11,13,12,R)
 elif name=='paint':
  circle(6,9,6,K);circle(6,9,5,Y);circle(8,11,1,X)
  for x,y,c in [(5,6,R),(3,9,B),(5,12,G)]:circle(x,y,1,c)
  ln(K,7,10,13,0,15,1,8,11,4,13,6,9,8,8);ln(O,8,9,14,1);ln(Y,9,8,13,2);q(6,9,8,10,T);ln(C,5,12,7,10)
 elif name=='package':
  for x in range(14):
   u=x+1;y=1+abs(x-6)//3;v=12+min(x//3,(13-x)//2)
   q(u,y,u,v,K);q(u,y+1,u,v-1,O if x>=9 else Y)
  ln(K,1,3,10,6,14,3);ln(K,10,6,10,14);ln(K,1,3,1,12,10,15,14,12,14,3)
  ln(W,10,3,6,5,6,12);ln(N,11,3,7,5,7,12)
 elif name=='solitaire':
  frame(1,1,10,12,W);glyph(2,3,'##.## ##### .###. ..#..',R)
  frame(5,4,14,15,W);glyph(7,6,'..#.. .###. ##### ##### ..#.. .###.',K)
 elif name=='mine':
  for x,y in [(7,0),(0,7),(2,2),(2,12)]:ln(K,x,y,14-x,14-y)
  circle(7,7,5,K);circle(6,6,3,D);q(4,4,6,5,W);q(9,8,10,9,R)
 elif name in ('bin','trash','full'):
  frame(3,4,12,14,S);q(4,5,4,12,W)
  for x in [6,9,11]:q(x,7,x,12,D)
  if name=='full':frame(3,1,8,7,W);frame(8,2,12,6,Y);q(6,3,8,5,R)
  else:frame(5,1,10,4,W)
  frame(2,4,13,6,T);q(3,5,9,5,C)
 elif name=='camera':
  frame(4,2,10,5,D);frame(0,4,15,13,T);q(1,5,14,6,S);q(12,5,13,6,Y);circle(7,9,4,K);circle(7,9,3,W);circle(7,9,2,N);dot(6,8,C)
 elif name=='mail':
  frame(0,3,15,12,W);ln(T,1,11,7,6,14,11);ln(K,1,4,7,9,14,4);q(6,8,9,9,R)
 elif name in ('user','users'):
  for x,y,c in ([(0,1,T),(7,4,B)] if name=='users' else [(3,2,T)]):
   circle(x+4,y+3,3,K);circle(x+4,y+3,2,Y);q(x+2,y+1,x+6,y+2,O)
   frame(x,y+7,x+8,y+11,c);q(x+2,y+7,x+6,y+7,c);q(x+1,y+8,x+2,y+8,W)
 elif name in ['globe','web']:
  circle(7,7,7,K);circle(7,7,6,B)
  glyph(2,2,'...###. .####.. ####... .##.... ..###.. ....##. ...##.. ...#...',L)
  glyph(9,4,'.### #### .##. ..#.',G)
  ln(C,2,5,4,3,6,2)
  if name=='web':ln(Y,1,8,3,11,10,9,15,5,14,3)
 elif name in ['network','net']:
  q(2,8,13,8,N);q(7,4,8,8,N);q(2,9,2,10,N);q(13,9,13,10,N)
  for x,y in [(4,0),(0,10),(9,10)]:
   frame(x,y,x+6,y+4,T);q(x+1,y+1,x+4,y+2,C);q(x+2,y+5,x+4,y+5,K)
 elif name in ('gear','settings'):
  for i in range(4):
   x=round(6*math.cos(i*math.pi/4));y=round(6*math.sin(i*math.pi/4))
   for j in [-1,1]:frame(6+x*j,6+y*j,9+x*j,9+y*j,O)
  circle(7,7,5,K);circle(7,7,4,Y if name=='gear' else S);circle(7,7,2,K);circle(7,7,1,X)
 else:return None
 return bytes(a.d)

def overlay(a,b,size):
 n=a.n
 for k in [0,1]:
  for j,c in enumerate(b):
   if c==X:continue
   x=n-size+j%size;y=n-size+j//size
   if k:a.span(x,y,x,y,c)
   else:a.span(x-1,y-1,x+1,y+1,W)
@lru_cache(maxsize=1024)
def small(name,n):
 if n<=12 and name=='speaker':return original(name,n)
 if n<=12 and name in m8:return fit(m8[name],8,n)
 if n<=12 and name=='power':return original(name,n)
 if n<=12 and name in ['speaker','explorer','settings']:return original(name,n)
 if n>=13:
  d=paint16(name)
  if d:return fit(d,16,n)
 if '+' in name:
  base,mark=name.split('+')
  a=Canvas(n)
  a.d[:]=small(base,n)
  if n<=12:
   key=badges.get(mark)
   if not key:key=fit(small(mark,8),8,5)
   size=5 if n>=9 else 4
   if size==4 and mark in marks:key=marks[mark]
   elif size==4:key=fit(key,5,4)
  else:
   size=8 if n>=15 else 7
   key=fit(small(mark,8),8,size)
  if mark=='grid' and size<=5:key=fit(mask('bbgg bbgg rrtt rrtt'),4,size)
  if mark=='move' and size<=5:key=fit(mask('..b. .bbb b.b. b...'),4,size)
  if mark=='spark' and size>=7:key=fit(mask('...r... .r.y.r. ..yyy.. ryywyyr ..yyy.. .r.y.r. ...r...'),7,size)
  overlay(a,key,size)
  return bytes(a.d)
 if n<=12 and name in ['documents','pictures','movies','tunes']:
  k=small('folder+'+dict(documents='file',pictures='photo',movies='film',tunes='music')[name],n)
  a=bytearray(k);a[2*n+1:2*n+4]=bytes([T,C,T]);return bytes(a)
 return original(name,n)
