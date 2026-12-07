import random, time
Infinitive_Verbs_List = [
     ["escuchar","gustar","acostarse","ducharse","despertarse"],
     ["comer","beber"],
     ["vivir","escribir"]
     ]
Translated_Infinitive_Verbs_list = ["","",""]
Present = [["o","as","a","amos","áis","an"],["o","es","e","emos","éis","en"],["o","es","e","imos","ís","en"]]
Irregular_Present = []
Reflex_Check = False
Reflexive_Start = ["me","te","se","nos","os","se"]
Attempts, Mistakes, Total_Attempts = 0, 0, 1 #int(input("How many attempts would you like?"))

while Attempts != Total_Attempts: 
     ArErIr = random.randint(0,2)
     C_ArErIr = Infinitive_Verbs_List[ArErIr] #'C' means 'Chosen'
     print(C_ArErIr)
     Inf = random.randint(0, (len(C_ArErIr)-1))
     C_Inf = Infinitive_Verbs_List[ArErIr][Inf]
     print(C_Inf)
     if C_Inf[-2]+C_Inf[-1] in ("ar", "er", "ir"):
          ToBeRemoved = C_Inf[-2] + C_Inf[-1]
          Reflex_Check = False
     else: #Ignore this comment: same as 'elif C_Inf[-4]+C_Inf[-3]+C_Inf[-2]+C_Inf[-1] == "arse" or "erse" or "irse":'
          ToBeRemoved = C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1]
          Reflex_Check = True
     Ending = random.randint(0,5)
     Slot, C_Reflexive_Start = Present[ArErIr][Ending], Reflexive_Start[Ending]
     def Conjugation(C_I, R_Check, C_R_S, Pres): 
          Inf_Length = len(C_I) - 2
          print(C_R_S)
          print(C_I)
          if R_Check == True: 
               C_I = C_I[:-4] #removes last 4 letters of the string variable
               C_I = C_R_S + " " + C_I
          elif R_Check == False:
               C_I = C_I[:-2] #Ain't NO way this worked, Pran's goated yet again
          print(C_I)
          Jug = C_I + Pres
          print(Jug)
          return Jug
     Conjugated = Conjugation(C_Inf, Reflex_Check, C_Reflexive_Start, Slot)
     print("Leeeeeak")
     #Asked_Spanish = input("Leeeeeak")
     Attempts += 1
#Abbreviations will go something like "F[irst word]_S[econd word]" [for fuctions maybe [I guess that could be why I use them]]
#I might exclude 'Irregular' verbs or sort them into their own categor[y/ies] Idk

#There's gonna be levels to this:
#Level 1: It's just conjugating [a/some] word[s] w/o any additional stuff
#Level 2: Phrases with Level 1 stuff
#Level 3: Full sentences (I guess)
#Other stuff: Accounting for accents [e.g: "i" instead of "í"], Spanish2Englsh/English2Spanish toggle
# Deciding between togglable stuff in 1 file only or over multiple files,
# Actually being 100% accurate, fast & efficient (cuz why else would I be making this)