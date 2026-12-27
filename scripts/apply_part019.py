from pathlib import Path
import re
root=Path("engine")
p=root/"src/data/trainers.party"
s=p.read_text()
party="""=== TRAINER_NORMAN_1 ===
Name: ROWAN
Class: Leader
Pic: Leader Norman
Gender: Male
Music: Male
Items: Potion
Double Battle: No
AI: Basic Trainer

Oddish
Level: 11
- Absorb
- Acid
- Sweet Scent

Bellsprout
Level: 13
- Vine Whip
- Growth
- Wrap

Ivysaur @ Oran Berry
Level: 15
- Vine Whip
- Tackle
- Leech Seed
- Growl

"""
s,n=re.subn(r"=== TRAINER_NORMAN_1 ===\n.*?(?=^=== )",lambda m:party,s,flags=re.M|re.S)
assert n==1
p.write_text(s)
p=root/"data/maps/PetalburgCity_Gym/scripts.inc"
s=p.read_text()
s,n=re.subn(r"(PetalburgCity_Gym_EventScript_Norman::\n).*?(?=^PetalburgCity_Gym_EventScript_BeginWallyTutorialSouth::)",lambda m:m.group(1)+r'''    lock
    faceplayer
    goto_if_set FLAG_BADGE01_GET, Asteria_RowanDone
    msgbox Asteria_RowanIntro, MSGBOX_DEFAULT
    trainerbattle_no_intro TRAINER_NORMAN_1, Asteria_RowanDefeat
    setflag FLAG_BADGE01_GET
    setflag FLAG_DEFEATED_PETALBURG_GYM
    setvar VAR_PETALBURG_GYM_STATE, 7
    msgbox Asteria_RowanBadge, MSGBOX_DEFAULT
    release
    end

Asteria_RowanDone::
    msgbox Asteria_RowanBadge, MSGBOX_DEFAULT
    release
    end

Asteria_RowanIntro:
    .string "ROWAN: Welcome to Amberwick Gym!\p"
    .string "Show me how your partners grow.$"

Asteria_RowanDefeat:
    .string "Your bond is stronger than I thought.$"

Asteria_RowanBadge:
    .string "ROWAN: You have earned the Leaf Badge!$"

''',s,flags=re.M|re.S)
assert n==1
p.write_text(s)
