"""Second pass. The original source supplies the middle sizes unchanged."""
from atlas_base import *
from atlas_base import draw as original
from small import small
from large import large
@lru_cache(maxsize=2400)
def draw(name,n):
 if n<19:return small(name,n)
 if n>=48:return large(name,n)
 return original(name,n)
