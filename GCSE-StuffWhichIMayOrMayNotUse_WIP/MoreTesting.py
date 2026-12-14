import random, time
T_Var = "Extraordinaryer"
print(T_Var)
HalfA, HalfB, Second, T_V_Es = [], [], False, T_Var.count("E") + T_Var.count("e")
T_V_L = len(T_Var)
for i in range(T_V_L):
    Insertable = T_Var[i]
    if Second == False:
        HalfA.append(T_Var[i])
    elif Second == True:
        HalfB.append(T_Var[i])
    time.sleep(0.1)
    if str.lower(T_Var[i]) == "e":
        T_V_Es -= 1
        if T_V_Es == 0:
            Second, Changed = True, "o"
            HalfA.pop()
            print(HalfA) 
print(HalfA, HalfB)
def ListSticker(Half):
    StuckHalf = ""
    for i in range(len(Half)):
        StuckHalf = StuckHalf + Half[i]
    print(StuckHalf)
    return StuckHalf
StuckHalfA, StuckHalfB = ListSticker(HalfA), ListSticker(HalfB)
Final = StuckHalfA + Changed + StuckHalfB
print(Final)