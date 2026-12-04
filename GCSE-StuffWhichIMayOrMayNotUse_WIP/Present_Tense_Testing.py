import random, time
Infinitive_Verbs_List = [["escuchar","gustar"],["comer","beber"],["vivir","escribir"]]
Translated_Infinitive_Verbs_list = ["","",""]
Present = [["o","as","a","amos","áis","an"],["o","es","e","emos","éis","en"],["o","es","e","imos","ís","en"]]
Irregular_Present = []
Attempts, Mistakes, Total_Attempts = 0, 0, 1 #int(input("How many attempts would you like?"))
while Attempts != Total_Attempts: 
     ArErIr = random.randint(0, 2)
     Chosen_ArErIr = Infinitive_Verbs_List[ArErIr]
     print(Chosen_ArErIr)
     Inf = random.randint(0, (len(Chosen_ArErIr)-1))
     Chosen_Inf = Infinitive_Verbs_List[ArErIr][Inf]
     print(Chosen_Inf)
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