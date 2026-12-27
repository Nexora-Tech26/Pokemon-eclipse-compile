from pathlib import Path
import json,re,struct
root=Path("engine")
p=root/"src/data/region_map/region_map_sections.json"
d=json.loads(p.read_text())
next(x for x in d["map_sections"] if x["id"]=="MAPSEC_OLDALE_TOWN")["name"]="BRIARHAVEN"
p.write_text(json.dumps(d,indent=2)+"\n")
p=root/"data/maps/OldaleTown/scripts.inc"
s=p.read_text()
for label,lines in {
"TownSign":["BRIARHAVEN\\n","A haven beyond the woods.$"],
"SavingMyProgress":["Travelers come here from\\n","Willow Forest every day.$"],
"FinishedSketchingFootprints":["Strange tracks appeared last night.\\p","They vanished near the woods.$"]
}.items():
    pattern=r"(OldaleTown_Text_"+label+r":\n)(?:[ \t]*\.string[^\n]*\n)+"
    s=re.sub(pattern,lambda m:m.group(1)+"".join('\t.string "'+line+'"\n' for line in lines),s)
p.write_text(s)
l=next(x for x in json.loads((root/"data/layouts/layouts.json").read_text())["layouts"] if x["name"]=="OldaleTown_Layout")
p=root/l["blockdata_filepath"]
b=bytearray(p.read_bytes())
w,h=l["width"],l["height"]
n=0
for y in range(2,h-2):
    for x in range(2,w-2):
        i=2*(y*w+x)
        v=struct.unpack_from("<H",b,i)[0]
        if v&1023==1 and (x*5+y*3)%11==0:
            struct.pack_into("<H",b,i,(v&~1023)|4)
            n+=1
p.write_bytes(b)
print("Briarhaven decorations:",n)
