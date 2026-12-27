from pathlib import Path
import re,json,struct
root=Path("engine")
p=root/"Makefile"
s=p.read_text()
s,n=re.subn(r"^BUILD_NAME\s*\?=\s*.*$", "BUILD_NAME ?= asteria",s,count=1,flags=re.M)
assert n==1
p.write_text(s)
layouts=json.loads((root/"data/layouts/layouts.json").read_text())["layouts"]
for name in ("LittlerootTown_Layout","Route101_Layout"):
    layout=next(x for x in layouts if x["name"]==name)
    p=root/layout["blockdata_filepath"]
    b=bytearray(p.read_bytes())
    w,h=layout["width"],layout["height"]
    edits=0
    for y in range(2,h-2):
        for x in range(2,w-2):
            i=2*(y*w+x)
            old=struct.unpack_from("<H",b,i)[0]
            if old&1023==1 and (x*7+y*11)%17==0:
                struct.pack_into("<H",b,i,(old&~1023)|(3 if (x+y)%2 else 4))
                edits+=1
    p.write_bytes(b)
    print(name,edits,"additional meadow tiles")
