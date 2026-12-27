from pathlib import Path
p=Path("engine/data/maps/LittlerootTown/scripts.inc")
s=p.read_text()
s=s.replace("LittlerootTown_OnFrame:\n","LittlerootTown_OnFrame:\n\tmap_script_2 VAR_LITTLEROOT_INTRO_STATE, 7, Eclipse_AdrianMeet\n")
s+=r'''
Eclipse_AdrianMeet::
    lockall
    setflag FLAG_HIDE_LITTLEROOT_TOWN_BRENDANS_HOUSE_TRUCK
    setflag FLAG_HIDE_LITTLEROOT_TOWN_MAYS_HOUSE_TRUCK
    clearflag FLAG_HIDE_LITTLEROOT_TOWN_RIVAL
    addobject LOCALID_LITTLEROOT_RIVAL
    checkplayergender
    call_if_eq VAR_RESULT, MALE, Eclipse_AdrianMale
    call_if_eq VAR_RESULT, FEMALE, Eclipse_AdrianFemale
    msgbox Eclipse_AdrianGreeting, MSGBOX_DEFAULT
    closemessage
    removeobject LOCALID_LITTLEROOT_RIVAL
    setflag FLAG_HIDE_LITTLEROOT_TOWN_RIVAL
    setvar VAR_LITTLEROOT_INTRO_STATE, 8
    warp MAP_LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB, 6, 5
    waitstate
    releaseall
    end

Eclipse_AdrianMale::
    setobjectxy LOCALID_LITTLEROOT_RIVAL, 6, 10
    return

Eclipse_AdrianFemale::
    setobjectxy LOCALID_LITTLEROOT_RIVAL, 13, 10
    return

Eclipse_AdrianGreeting:
    .string "ADRIAN: Hey! Finally awake?\p"
    .string "The professor is expecting us.\n"
    .string "Come on, let's go!$"
'''
p.write_text(s)
