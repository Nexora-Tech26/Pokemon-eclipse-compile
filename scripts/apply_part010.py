from pathlib import Path
root=Path("engine")
p=root/"Makefile"
s=p.read_text().replace("PKMN ECLIPSE","PKMN ASTERIA").replace("BUILD_NAME ?= eclipse","BUILD_NAME ?= asteria")
p.write_text(s)
p=root/"data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc"
s=p.read_text().replace("setvar VAR_BIRCH_LAB_STATE, 2\n    setvar VAR_LITTLEROOT_INTRO_STATE, 9","setvar VAR_BIRCH_LAB_STATE, 3\n    setvar VAR_LITTLEROOT_INTRO_STATE, 9")
s=s.replace("LittlerootTown_ProfessorBirchsLab_OnFrame:\n","LittlerootTown_ProfessorBirchsLab_OnFrame:\n\tmap_script_2 VAR_LITTLEROOT_INTRO_STATE, 9, Asteria_Challenge\n")
s+=r'''
Asteria_Challenge::
    lockall
    msgbox Asteria_ChallengeText, MSGBOX_DEFAULT
    msgbox Asteria_RefusalText, MSGBOX_DEFAULT
    call LittlerootTown_ProfessorBirchsLab_EventScript_ReceivePokedex
    giveitem ITEM_POKE_BALL, 5
    setflag FLAG_ADVENTURE_STARTED
    setflag FLAG_RECEIVED_RUNNING_SHOES
    setvar VAR_BIRCH_LAB_STATE, 5
    setvar VAR_OLDALE_TOWN_STATE, 1
    setvar VAR_LITTLEROOT_RIVAL_STATE, 4
    setvar VAR_LITTLEROOT_TOWN_STATE, 4
    setvar VAR_LITTLEROOT_INTRO_STATE, 10
    releaseall
    end

Asteria_ChallengeText:
    .string "ADRIAN: Our first battle! Ready?\p"
    .string "Wait... Why won't they move?$"

Asteria_RefusalText:
    .string "PROFESSOR: Strange. Both of them\n"
    .string "seem to sense something.\p"
    .string "We should stop for now.$"
'''
p.write_text(s)
