from pathlib import Path
p=Path("engine/data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc")
s=p.read_text()
s=s.replace("LittlerootTown_ProfessorBirchsLab_OnFrame:\n","LittlerootTown_ProfessorBirchsLab_OnFrame:\n\tmap_script_2 VAR_LITTLEROOT_INTRO_STATE, 8, Eclipse_LabIntro\n")
s+=r'''
Eclipse_LabIntro::
    lockall
    addobject LOCALID_BIRCHS_LAB_BIRCH
    setobjectxy LOCALID_BIRCHS_LAB_BIRCH, 6, 4
    addobject LOCALID_BIRCHS_LAB_RIVAL
    setobjectxy LOCALID_BIRCHS_LAB_RIVAL, 5, 5
    msgbox Eclipse_LabWelcome, MSGBOX_DEFAULT
    closemessage
    special ChooseStarter
    waitstate
    setflag FLAG_RESCUED_BIRCH
    setflag FLAG_SYS_POKEMON_GET
    setvar VAR_BIRCH_LAB_STATE, 2
    setvar VAR_LITTLEROOT_INTRO_STATE, 9
    releaseall
    end

Eclipse_LabWelcome:
    .string "PROFESSOR: Welcome, both of you!\p"
    .string "Today your journey begins.\p"
    .string "Choose your first partner.$"
'''
p.write_text(s)
