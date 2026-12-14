import random, time
T_Var = "ExtraErdinary"
print(T_Var)
T_V_Es = T_Var.count("E")
T_V_L = len(T_Var) - 1
print(T_V_L)
for i in range(T_V_L):
    time.sleep(0.3)
    if str.lower(T_Var[i]) == "e":
        T_V_Es -= 1
        print("oxtraordinary")
print(T_V_Es)