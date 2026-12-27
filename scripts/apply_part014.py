from pathlib import Path
import json,struct
root=Path("engine")
p=root/"data/maps/Route101/map.json"
m=json.loads(p.read_text())
l=next(x for x in json.loads((root/"data/layouts/layouts.json").read_text())["layouts"] if x["name"]=="Route101_Layout")
q=root/l["blockdata_filepath"]
b=bytearray(q.read_bytes())
w,h=l["width"],l["height"]
occupied={(e["x"],e["y"]) for e in m["object_events"]+m["bg_events"]}
cells=struct.unpack("<"+"H"*(w*h),b)
candidates=[]
for y in range(2,h-2):
    for x in range(2,w-2):
        i=y*w+x
        if (x,y) in occupied or cells[i]&1023!=13 or cells[i]&0xC00: continue
        if sum((cells[j]&1023) in (1,3,4,13) for j in (i-1,i+1,i-w,i+w))>=3:
            candidates.append((x,y))
for x,y in candidates[:8]:
    i=y*w+x
    struct.pack_into("<H",b,i*2,(cells[i]&~1023)|1)
q.write_bytes(b)
if candidates:
    x,y=candidates[0]
    m["bg_events"].append({"type":"sign","x":x,"y":y,"elevation":0,"player_facing_dir":"BG_EVENT_PLAYER_FACING_ANY","script":"Asteria_ForestSecret"})
p.write_text(json.dumps(m,indent=2)+"\n")
p=root/"data/maps/Route101/scripts.inc"
p.write_text(p.read_text()+r'''
Asteria_ForestSecret::
    msgbox Asteria_ForestSecretText, MSGBOX_SIGN
    end

Asteria_ForestSecretText:
    .string "A quiet clearing. Someone has\n"
    .string "carved a crescent into a stone.$"
''')
print("Clearing tiles:",min(len(candidates),8))
