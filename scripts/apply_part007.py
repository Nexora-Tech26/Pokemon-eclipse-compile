from pathlib import Path
import re
root=Path("engine")
for gender,house in [("MALE","Brendans"),("FEMALE","Mays")]:
    p=root/f"data/maps/LittlerootTown_{house}House_2F/scripts.inc"
    s=p.read_text()
    prefix=f"LittlerootTown_{house}House_2F"
    s=s.replace(f"map_script MAP_SCRIPT_ON_TRANSITION, {prefix}_OnTransition",f"map_script MAP_SCRIPT_ON_TRANSITION, {prefix}_OnTransition\n\tmap_script MAP_SCRIPT_ON_FRAME_TABLE, {prefix}_EclipseFrame")
    s+=f'''
{prefix}_EclipseFrame:
    map_script_2 VAR_LITTLEROOT_INTRO_STATE, 0, {prefix}_EclipseWake
    .2byte 0

{prefix}_EclipseWake::
    checkplayergender
    goto_if_ne VAR_RESULT, {gender}, {prefix}_EclipseSkip
    lockall
    setvar VAR_LITTLEROOT_INTRO_STATE, 7
    msgbox {prefix}_EclipseWakeText, MSGBOX_DEFAULT
    releaseall
    end

{prefix}_EclipseSkip::
    end

{prefix}_EclipseWakeText:
    .string "MOM: {{PLAYER}}, are you awake?\\p"
    .string "Come downstairs, dear!\\n"
    .string "Adrian is waiting outside.$"
'''.replace("{PLAYER}","{PLAYER}")
    p.write_text(s)
p=root/"data/maps/LittlerootTown_BrendansHouse_1F/scripts.inc"
s=p.read_text()
s=re.sub(r'(PlayersHouse_1F_Text_DidYouMeetProfBirch:\n)(?:\s*\.string[^\n]*\n)+',lambda m:m.group(1)+'\t.string "MOM: Adrian is waiting outside.\\p"\n\t.string "Have a lovely day, dear!$"\n',s)
p.write_text(s)
