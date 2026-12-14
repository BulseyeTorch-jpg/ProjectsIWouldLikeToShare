import random, time
Infinitive_Verbs_List = [
     ["escuchar","gustar","acostarse","ducharse","despertarse","estar","estar"],
     ["comer","beber","ser","ser","tener","tener"],
     ["vivir","escribir","ir","ir","irse","irse","irse","decir","decir","venir","venir"] 
     ]

Irregular_Present_List = [
    ["estar"],
    ["ser"],
    ["ir"]
    ]

Translated_Irregular_Present_List = ["","",""]
Present = [["o","as","a","amos","áis","an"],["o","es","e","emos","éis","en"],["o","es","e","imos","ís","en"]]
Reflex_Check = False
Reflexive_Start = ["me","te","se","nos","os","se"]
Attempts, Mistakes, Total_Attempts = 0, 0, 1 #int(input("How many attempts would you like?"))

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
     def Conjugation(C_I, R_Check, C_R_S, Pres, End): 
          Inf_Length = len(C_I) - 2
          print(C_I)
          if R_Check == True: 
               C_I = C_I[:-4] #removes last 4 letters of the string variable
               C_I = C_R_S + " " + C_I
          elif R_Check == False:
               C_I = C_I[:-2] #Ain't NO way this worked, Pran's goated yet again
          print(C_I)

          match C_I:
               case "s":
                    TemporaryList = ["soy","eres","es","somos","sois","son"]
                    Jug = TemporaryList[End]
               case "est":
                    TemporaryList = ["estoy","estás","está","estamos","estáis","están"]
                    Jug = TemporaryList[End]
               case "ten":
                    TemporaryList = ["tengo","tienes","tiene","tenemos","tenéis","tienen"]
                    Jug = TemporaryList[End]
               case "" if R_Check == False: #ir
                    TemporaryList = ["voy","vas","va","vamos","vais","van"]
                    Jug = TemporaryList[End]
               case "dec" if R_Check == False: #ir
                    TemporaryList = ["digo","dices","dice","decismos","decís","dicen"]
                    Jug = TemporaryList[End]
               case "ven" if R_Check == False: #ir
                    TemporaryList = ["vengo","vienes","viene","venimos","venís","vienen"]
                    Jug = TemporaryList[End]
               case "me "|"te "|"se "|"nos "|"os "|"se ": #irse
                    TemporaryList = ["voy","vas","va","vamos","vais","van"]
                    Jug = C_I + TemporaryList[End]
               case _:
                    Jug = C_I + Pres

          print(Jug)
          return Jug
     Conjugated = Conjugation(C_Inf, Reflex_Check, C_Reflexive_Start, Slot, Ending)
     print("Leeeeeak")
     #Asked_Spanish = input("Leeeeeak")
     Attempts += 1
