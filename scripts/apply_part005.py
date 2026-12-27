from pathlib import Path
import re
root=Path("engine")
p=root/"data/maps/LittlerootTown/scripts.inc"
s=p.read_text()
assert "Where every journey begins." in s
p.write_text(s.replace("Where every journey begins.","Asteria's quiet woodland home."))
p=root/"src/data/region_map/region_map_sections.json"
import json
d=json.loads(p.read_text())
m=[x for x in d["map_sections"] if x["id"]=="MAPSEC_ROUTE_101"]
assert len(m)==1
m[0]["name"]="WILLOW FOREST"
p.write_text(json.dumps(d,indent=2)+"\n")
print("Part005: forest map name and town sign updated")
