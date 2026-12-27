from pathlib import Path
import json,struct
root=Path("engine")
p=root/"data/maps/Route101/map.json"
m=json.loads(p.read_text())
m["coord_events"]=[e for e in m["coord_events"] if e.get("var")!="VAR_ROUTE101_STATE"]
# Retain original local IDs for compatibility with existing scripts.
layouts=json.loads((root/"data/layouts/layouts.json").read_text())["layouts"]
l=next(x for x in layouts if x["name"]=="Route101_Layout")
b=(root/l["blockdata_filepath"]).read_bytes()
w,h=l["width"],l["height"]
cells=struct.unpack("<"+"H"*(w*h),b)
occupied={(e["x"],e["y"]) for e in m["object_events"]+m["bg_events"]}
placed=0
for y in range(3,h-3):
    for x in range(3,w-3):
        if placed>=4: break
        if (x,y) in occupied or cells[y*w+x]&1023!=1: continue
        if sum((cells[j]&1023)==1 for j in (y*w+x-1,y*w+x+1,(y-1)*w+x,(y+1)*w+x))<4: continue
        if any(abs(x-a)+abs(y-c)<3 for a,c in occupied): continue
        m["object_events"].append({"graphics_id":"OBJ_EVENT_GFX_CUTTABLE_TREE" if placed%2==0 else "OBJ_EVENT_GFX_BREAKABLE_ROCK","x":x,"y":y,"elevation":3,"movement_type":"MOVEMENT_TYPE_FACE_DOWN","movement_range_x":0,"movement_range_y":0,"trainer_type":"TRAINER_TYPE_NONE","trainer_sight_or_berry_tree_id":"0","script":"Asteria_ForestScenery","flag":"0"})
        occupied.add((x,y))
        placed+=1
p.write_text(json.dumps(m,indent=2)+"\n")
p=root/"data/maps/Route101/scripts.inc"
p.write_text(p.read_text()+r'''
Asteria_ForestScenery::
    msgbox Asteria_ForestSceneryText, MSGBOX_SIGN
    end

Asteria_ForestSceneryText:
    .string "The forest is peaceful here.$"
''')
print("Forest scenery objects:",placed)
