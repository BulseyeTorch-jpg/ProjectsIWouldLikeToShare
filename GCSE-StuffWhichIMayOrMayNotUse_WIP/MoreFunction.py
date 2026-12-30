import random, time

Infinitive_Verbs_List = [
    ["escuchar","gustar","acostarse","ducharse","despertarse","estar","estar","nevar","nevar","nevar","nevar","empezar","empezar","empezar","empezar"],
    ["comer","beber","ser","ser","tener","tener"],
    ["vivir","escribir","ir","ir","irse","irse","irse","decir","decir","venir","venir","preferir","preferir","preferir","preferir","preferir","preferir"] 
    ]

Translated_Irregular_Present_List = ["","",""]
Present = [["o","as","a","amos","áis","an"],["o","es","e","emos","éis","en"],["o","es","e","imos","ís","en"]]
Reflex_Check = False
Reflexive_Start = ["me","te","se","nos","os","se"]
Attempts, Mistakes, Total_Attempts = 0, 0, 1 #int(input("How many attempts would you like?"))

def ListSticker(Half):
    StuckHalf = ""
    for i in range(len(Half)):
        StuckHalf = StuckHalf + Half[i]
    print(StuckHalf)
    return StuckHalf

def Infinimaker(C_I, Count_C, Count_L, Stem):
    T_Var, Changed = "Extraordinaryer", " -Broken- "
    HalfA, HalfB, Second, T_V_Es = [], [], False, T_Var.count(Count_C) + T_Var.count(Count_L)
    print(T_V_Es)
    T_V_L = len(C_I)
    for i in range(T_V_L):
        if Second == False:
            HalfA.append(C_I[i])
        elif Second == True:
            HalfB.append(C_I[i])
        time.sleep(0.1)
        if str.lower(C_I[i]) == Count_C or str.lower(C_I[i]) == Count_L:
            T_V_Es -= 1
            if T_V_Es == 0:
                Second, Changed = True, Stem
                HalfA.pop()
    print(HalfA, HalfB)
    print(Changed)

    StuckHalfA, StuckHalfB = ListSticker(HalfA), ListSticker(HalfB)
    Final = StuckHalfA + Changed + StuckHalfB
    print(Final)
    return Final

while Attempts != Total_Attempts: 
    ArErIr = random.randint(0,2)
    C_ArErIr = Infinitive_Verbs_List[ArErIr] #'C' means 'Chosen'
    Inf = random.randint(0, (len(C_ArErIr)-1))
    C_Inf = Infinitive_Verbs_List[ArErIr][Inf]
    if C_Inf[-2]+C_Inf[-1] in ("ar", "er", "ir"):
        ToBeRemoved = C_Inf[-2] + C_Inf[-1]
        Reflex_Check = False
    else: #Ignore this comment: same as 'elif C_Inf[-4]+C_Inf[-3]+C_Inf[-2]+C_Inf[-1] == "arse" or "erse" or "irse":'
        ToBeRemoved = C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1]
        Reflex_Check = True
    Ending = random.randint(0,5)
    Slot, C_Reflexive_Start = Present[ArErIr][Ending], Reflexive_Start[Ending]
    def Conjugation_Present(C_I, R_Check, C_R_S, Pres, End): 
        Inf_Length = len(C_I) - 2
        print(C_I)
        if R_Check == True: 
            C_I = C_I[:-4] #removes last 4 letters of the string variable
            C_I = C_R_S + " " + C_I
        elif R_Check == False:
            C_I = C_I[:-2] #Ain't NO way this worked, Pran's goated yet again
        print(C_I)
        match C_I:
            case "nev"|"prefer"|"empez"|"me divert"|"te divert"|"se divert"|"nos divert"|"os divert"|"se divert"|"me despert"|"te despert"|"se despert"|"nos despert"|"os despert"|"se despert" if Ending in (0, 1, 2, 5):
                Count_Capital, Count_Lowercase, Stem = "E", "e", "ie"
                C_I = Infinimaker(C_I, Count_Capital, Count_Lowercase, Stem)
            case _:
                pass
        match C_I:
            case "" if R_Check == False: #ir
                TemporaryList = ["voy","vas","va","vamos","vais","van"]
                Jug = TemporaryList[End]
            case "me "|"te "|"se "|"nos "|"os "|"se ": #irse
                TemporaryList = ["voy","vas","va","vamos","vais","van"]
                Jug = C_I + TemporaryList[End]
            case _:
                print(C_I)
                Jug = C_I + Pres

        print(Jug)
        return Jug
    Conjugated = Conjugation_Present(C_Inf, Reflex_Check, C_Reflexive_Start, Slot, Ending)
    print("Leeeeeak")
    #Asked_Spanish = input("Leeeeeak")
    Attempts += 1

#T_Var = "Extraordinaryer"
#print(C_I)
#HalfA, HalfB, Second, T_V_Es = [], [], False, T_Var.count(Count_C) + T_Var.count(Count_L)
#T_V_L = len(C_I)
#for i in range(T_V_L):
#    if Second == False:
#        HalfA.append(C_I[i])
#    elif Second == True:
#        HalfB.append(C_I[i])
#    time.sleep(0.1)
#    if str.lower(C_I[i]) == "e":
#        T_V_Es -= 1
#        if T_V_Es == 0:
#            Second, Changed = True, "o"
#            HalfA.pop()
#print(HalfA, HalfB)
#def ListSticker(Half):
#    StuckHalf = ""
#    for i in range(len(Half)):
#        StuckHalf = StuckHalf + Half[i]
#    print(StuckHalf)
#    return StuckHalf
#StuckHalfA, StuckHalfB = ListSticker(HalfA), ListSticker(HalfB)
#Final = StuckHalfA + Changed + StuckHalfB
#print(Final)