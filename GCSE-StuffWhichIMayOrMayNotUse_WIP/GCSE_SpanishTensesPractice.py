import time, random
Infinitive_Verbs_List = [
["escuchar","gustar"],
["comer","beber"],
["vivir","escribir"]
]
Present = [["o","as","a","amos","áis","an"],["o","es","e","emos","éis","en"],["o","es","e","imos","ís","en"]]
Preterite = [["é","aste","ó","amos","asteís","aron"],["í","iste","ió","imos","isteis","ieron"],["í","iste","ió","imos","isteis","ieron"]]
Imperfect = [["aba","abas","aba","ábamos","abais","aban"],["ía","ías","ía","íamos","íais","ían"],["ía","ías","ía","íamos","íais","ían"]]
Future_Simple = ["é","ás","á","emos","eis","án"]
Conditional = ["ía","ías","ía","íamos","íais","ían"]
Present_Continuous = ["estoy","estás","está","estamos","estáis","están"]
Continuous_Participle = ["ando","iendo","iendo"]
Perfect_Participle = ["ado","ido","ido"]
Imperfect_Continuous = ["estaba","estabas","estaba","estamos","estáis","están"] #Also known as 'Past' Continuous???
Present_Perfect = ["he","has","ha","hemos","habéis","han"]
Immediate_Future = ["voy","vas","va","vamos","vais","van"]
Subjunctive = [] #Maybe 'Present' is just a form of it or something
Reflexive_StartOrEnd_Filter = ["me","te","se","nos","os","se",] #Should I only have 1 "se"? Reflexive can be applied to ANY tense, (infinitives of) reflexive verbs end in [ar/er/ir]se 
Irregular_Imperfect = [] #Easiest one by far
Irregular_Present = []
Irregular_That = []
Irregular_IllJustCoverThemNextTimeAndAllElseIMissed = []
#Abbreviations will go something like "F[irst word]_S[econd word]" [for fuctions maybe [I guess that could be why I use them]]
#I might exclude 'Irregular' verbs or sort them into their own categor[y/ies] Idk

#There's gonna be levels to this
#Level 1: It's just conjugating [a/some] word[s] w/o any additional stuff
#Level 2: Phrases with Level 1 stuff
#Level 3: Full sentences (I guess)
#Other stuff: Accounting for accents [e.g: "i" instead of "í"], Spanish2Englsh/English2Spanish toggle
# Deciding between togglable stuff in 1 file only or over multiple files,
# Actually being 100% accurate, fast & efficient (cuz why else would I be making this)