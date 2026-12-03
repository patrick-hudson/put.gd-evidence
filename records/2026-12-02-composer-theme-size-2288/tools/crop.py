"""Crop a window from two wall frames (with it, without it) given its known size: the left/top edges are the first
column/row inside the size-sized box where the frames differ along most of the edge."""
import sys
from PIL import Image, ImageChops
def crop(withw, without, w, h):
    a=Image.open(withw).convert('RGB'); b=Image.open(without).convert('RGB')
    m=ImageChops.difference(a,b).convert('L').point(lambda v:255 if v>4 else 0); px=m.load(); W,H=m.size
    best=None
    # score every candidate top-left by how much of the box's outline differs
    cols=[sum(1 for y in range(0,H,3) if px[x,y]) for x in range(W)]
    rows=[sum(1 for x in range(0,W,3) if px[x,y]) for y in range(H)]
    for x0 in range(0,W-w+1,1):
        s=cols[x0]+cols[x0+w-1]
        if best is None or s>best[0]: best=(s,x0)
    x0=best[1]; best=None
    for y0 in range(0,H-h+1):
        s=sum(1 for x in range(x0,x0+w,3) if px[x,y0])+sum(1 for x in range(x0,x0+w,3) if px[x,y0+h-1])
        if best is None or s>best[0]: best=(s,y0)
    return (x0,best[1],x0+w,best[1]+h)
if __name__=='__main__':
    box=crop(sys.argv[1],sys.argv[2],int(sys.argv[3]),int(sys.argv[4])); print(box)
    Image.open(sys.argv[1]).crop(box).save(sys.argv[5])
