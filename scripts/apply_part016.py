from pathlib import Path
import re,json
root=Path("engine/data/maps")
for house,dialogues in {
"House1":{"LeftPokemonGoesOutFirst":["I used to walk through Willow Forest\\n","with my partner every morning.\\p","Lately, it stops at the same tree.\\n","I wonder what it remembers.$"]},
"House2":{"PokemonLevelUp":["Welcome to Briarhaven, traveler.\\p","My husband keeps old records of\\n","the towns across Asteria.$"],"YoullGoFurtherWithStrongPokemon":["Some pages in my old atlas are blank.\\p","I could swear there was a town\\n","drawn there once.$"]}
}.items():
    folder=root/("OldaleTown_"+house)
    p=folder/"scripts.inc"
    s=p.read_text()
    for label,lines in dialogues.items():
        pattern=r"(OldaleTown_"+house+"_Text_"+label+r":\n)(?:[ \t]*\.string[^\n]*\n)+"
        s,n=re.subn(pattern,lambda m:m.group(1)+"".join('\t.string "'+line+'"\n' for line in lines),s)
        assert n==1,label
    p.write_text(s)
    p=folder/"map.json"
    m=json.loads(p.read_text())
    m["allow_running"]=True
    p.write_text(json.dumps(m,indent=2)+"\n")
print("Briarhaven: three resident dialogues replaced; indoor running enabled")
