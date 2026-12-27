from pathlib import Path
import re
root=Path("engine")
p=root/"src/data/trainers.party"
s=p.read_text()
for trainer,name,mon,level in [("RANDALL","ASH","Caterpie",9),("MARY","FERN","Oddish",10),("PARKER","REED","Bellsprout",10),("ALEXIA","IVY","Paras",11),("GEORGE","MOSS","Bulbasaur",11),("JODY","LINDEN","Exeggcute",12),("BERKE","BRIAR","Tangela",12)]:
    pattern=r"(=== TRAINER_"+trainer+r" ===\n)(.*?)(?=^=== |\Z)"
    def replace(m):
        header=m.group(2).split("\n\n",1)[0]
        header=re.sub(r"^Name:.*$","Name: "+name,header,flags=re.M)
        header=re.sub(r"^Items:.*\n","",header,flags=re.M)
        return m.group(1)+header+"\n\n"+mon+"\nLevel: "+str(level)+"\n\n"
    s,n=re.subn(pattern,replace,s,flags=re.M|re.S)
    assert n==1,trainer
p.write_text(s)
p=root/"data/maps/PetalburgCity_Gym/scripts.inc"
s=p.read_text()
s=s.replace("PetalburgCity_Gym_OnTransition:\n","PetalburgCity_Gym_OnTransition:\n\tcall_if_lt VAR_PETALBURG_GYM_STATE, 6, Asteria_OpenGym\n")
s=s.replace("PetalburgCity_Gym_OnLoad:\n","PetalburgCity_Gym_OnLoad:\n\tcall_if_lt VAR_PETALBURG_GYM_STATE, 6, Asteria_OpenGym\n")
s+=r'''
Asteria_OpenGym::
    setvar VAR_PETALBURG_GYM_STATE, 6
    return
'''
s=s.replace("setvar VAR_PETALBURG_GYM_STATE, 7\n    msgbox Asteria_RowanBadge","setvar VAR_PETALBURG_GYM_STATE, 7\n    call PetalburgCity_Gym_EventScript_UnlockAllDoors\n    special DrawWholeMapView\n    msgbox Asteria_RowanBadge")
p.write_text(s)
print("Seven gym trainer parties replaced; gym challenge unlocked")
