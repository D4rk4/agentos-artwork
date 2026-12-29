"""Run with Python 3.10+ without third-party packages."""
from roles import age,age_names,xp,win,roles
from draw import PAL,draw,X
from pathlib import Path
import struct,zlib,sys,csv,os,base64,json
from functools import lru_cache
sizes=[8,10,12,14,16,20,24,28,32,36,40,48,56,64,72,80,96,112,128]
def chunk(k,d):return struct.pack('>I',len(d))+k+d+struct.pack('>I',zlib.crc32(k+d))
def indexed(d,n,zoom=1):
 w=n*zoom
 raw=b''.join((b'\0'+b''.join(bytes([p])*zoom for p in d[i:i+n]))*zoom for i in range(0,n*n,n))
 return b'\x89PNG\r\n\x1a\n'+chunk(b'IHDR',struct.pack('>IIBBBBB',w,w,8,3,0,0,0))+chunk(b'PLTE',bytes.fromhex(''.join(PAL)+'000000'))+chunk(b'tRNS',bytes([255])*16+b'\0')+chunk(b'IDAT',zlib.compress(raw,6))+chunk(b'IEND',b'')
def dib(d,n):
 stride=(n*4+31)//32*4;mask=(n+31)//32*4
 pixels=bytearray(stride*n);alpha=bytearray(mask*n)
 for i,c in enumerate(d):
  y,x=divmod(i,n);y=n-1-y
  if c==X:alpha[y*mask+x//8]|=128>>(x%8)
  else:pixels[y*stride+x//2]|=c<<(4 if not x%2 else 0)
 return struct.pack('<IiiHHIIiiII',40,n,2*n,1,4,0,len(pixels)+len(alpha),0,0,16,0)+b''.join(bytes.fromhex(c)[::-1]+b'\0' for c in PAL)+pixels+alpha
def ico(blobs):
 head=struct.pack('<HHH',0,1,len(blobs));off=6+len(blobs)*16
 for n,b in blobs.items():
  head+=struct.pack('<BBBBHHII',n,n,16,0,1,4,len(b),off);off+=len(b)
 return head+b''.join(blobs.values())
def check_ico(blob,expected):
 assert struct.unpack_from('<HHH',blob)==(0,1,len(expected))
 for j,(n,d) in enumerate(expected.items()):
  w,h,p,z,planes,bits,length,off=struct.unpack_from('<BBBBHHII',blob,6+16*j)
  assert (w,h,p,z,planes,bits)==(n,n,16,0,1,4)
  stride=(n*4+31)//32*4;mask=(n+31)//32*4
  b=blob[off:off+length]
  assert len(b)==104+(stride+mask)*n and struct.unpack_from('<IiiHHI',b)==(40,n,n*2,1,4,0)
  assert b[40:104]==b''.join(bytes.fromhex(c)[::-1]+b'\0' for c in PAL)
  for y in range(n):
   u=(n-1-y)*stride+104;v=stride*n+(n-1-y)*mask+104
   for x in range(n):
    c=(b[u+x//2]>>(4-4*(x%2)))&15
    if b[v+x//8] & (128>>(x%8)):assert c==0;c=X
    assert c==d[y*n+x]
def build(root,dimensions):
 assert all(8<=n<=128 for n in dimensions)
 for s in ['ico','maps']+['png/'+str(n) for n in dimensions]: (root/s).mkdir(parents=True,exist_ok=True)
 if 32 in dimensions:(root/'age32').mkdir(exist_ok=True)
 for role in roles:
  images={n:draw(role,n) for n in dimensions}
  assert all(len(d)==n*n and max(d)<=16 and ((min(d)==16)==(role=='blank')) for n,d in images.items())
  for n,b in images.items():(root/'png'/str(n)/(role+'.png')).write_bytes(indexed(b,n))
  parts={n:dib(d,n) for n,d in images.items()}
  blob=ico(parts);check_ico(blob,images)
  (root/'ico'/(role+'.ico')).write_bytes(blob)
  if role in age_names and 32 in dimensions:
   b=ico({32:parts[32]});check_ico(b,{32:images[32]});(root/'age32'/(role+'.ico')).write_bytes(b)
 for name,ids in [('AgeNTOS',age),('XP-shell32',xp),('11-shell32',win)]:
  with (root/'maps'/(name+'.csv')).open('w',newline='') as f:
   writer=csv.writer(f,lineterminator="\n");writer.writerow(['slot' if name=='AgeNTOS' else 'resource_id','symbol','ico'])
   for i,role in sorted(ids.items()):writer.writerow([i,role,'ico/'+role+'.ico'])
 (root/'maps'/'palette.txt').write_text('\n'.join(PAL)+'\n')
 print(len(roles),'roles,',len(roles)*len(dimensions),'PNGs. All DIBs verified.')
if __name__=='__main__':
 build(Path('atlas'),sorted(set(map(int,sys.argv[1:]))) if sys.argv[1:] else sizes)
