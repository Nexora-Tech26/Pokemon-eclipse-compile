from pathlib import Path
import json,struct
root=Path("engine")
layouts=json.loads((root/"data/layouts/layouts.json").read_text())["layouts"]
l=next(x for x in layouts if x["name"]=="Route101_Layout")
p=root/l["blockdata_filepath"]
b=bytearray(p.read_bytes())
w,h=l["width"],l["height"]
cells=list(struct.unpack("<"+"H"*(w*h),b))
edits=0
for y in range(2,h-2):
    for x in range(2,w-2):
        i=y*w+x
        if cells[i]&1023 != 1: continue
        if (x-5)**2+(y-7)**2>9 and (x-13)**2+(y-14)**2>9: continue
        if sum((cells[j]&1023)==1 for j in (i-1,i+1,i-w,i+w))<3: continue
        struct.pack_into("<H",b,i*2,(cells[i]&~1023)|0x00D)
        edits+=1
p.write_bytes(b)
print("Willow Forest: added",edits,"tall grass tiles")
p=root/"data/maps/Route101/scripts.inc"
s=p.read_text()
s=s.replace('"ROUTE 101','"WILLOW FOREST')
p.write_text(s)
