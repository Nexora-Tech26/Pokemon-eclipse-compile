from pathlib import Path
import re
root=Path("engine/data/maps")
for folder,dialogs in {
"OldaleTown_PokemonCenter_1F":{"TrainersCanUsePC":["You can store your partners here.\\p","Travelers from across Asteria\\n","use this center.$"],"PokemonCentersAreGreat":["My partner was exhausted after\\n","our walk through Willow Forest.\\p","The nurse took good care of it.$"],"TradedInWirelessClub":["A traveler left for the northern road.\\p","They said the forest was unusually\\n","quiet last night.$"]},
"OldaleTown_Mart":{"ImGoingToBuyPokeBalls":["I'm packing supplies for the road\\n","north of Briarhaven.$"],"RestoreHPWithPotion":["Keep a Potion handy in the woods.\\p","A prepared traveler is a safe one.$"]}
}.items():
    p=root/folder/"scripts.inc"
    s=p.read_text()
    for label,lines in dialogs.items():
        pattern=r"("+folder+r"_Text_"+label+r":\n)(?:[ \t]*\.string[^\n]*\n)+"
        s,n=re.subn(pattern,lambda m:m.group(1)+"".join('\t.string "'+line+'"\n' for line in lines),s)
        assert n==1,label
    if folder.endswith("_Mart"):
        s=s.replace("OldaleTown_Mart_Pokemart_Expanded:\n","OldaleTown_Mart_Pokemart_Expanded:\n\t.2byte ITEM_REPEL\n\t.2byte ITEM_ESCAPE_ROPE\n\t.2byte ITEM_BURN_HEAL\n")
    p.write_text(s)
print("Part017: five dialogues and expanded shop inventory")
