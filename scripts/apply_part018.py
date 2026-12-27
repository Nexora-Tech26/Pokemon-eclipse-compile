from pathlib import Path
import json,re
root=Path("engine")
p=root/"src/data/region_map/region_map_sections.json"
d=json.loads(p.read_text())
next(x for x in d["map_sections"] if x["id"]=="MAPSEC_PETALBURG_CITY")["name"]="AMBERWICK"
p.write_text(json.dumps(d,indent=2)+"\n")
p=root/"data/maps/PetalburgCity/scripts.inc"
s=p.read_text()
for label,lines in {
"CitySign":["AMBERWICK\\n","Where the woodland trails meet.$"],
"GymSign":["AMBERWICK GYM\\n","The first trial of Asteria.$"],
"AreYouRookieTrainer":["Welcome to Amberwick!\\p","Our Gym welcomes new trainers.\\n","Prepare your partners first.$"],
"ThisIsPetalburgGym":["This is Amberwick Gym.$"]
}.items():
    s,n=re.subn(r"(PetalburgCity_Text_"+label+r":\n)(?:[ \t]*\.string[^\n]*\n)+",lambda m:m.group(1)+"".join('\t.string "'+line+'"\n' for line in lines),s)
    assert n==1,label
p.write_text(s)
p=root/"data/maps/PetalburgCity_Gym/scripts.inc"
s=p.read_text().replace("PETALBURG CITY POKéMON GYM","AMBERWICK POKéMON GYM")
p.write_text(s)
print("Amberwick identity and gym signage updated")
