import random, time
#TestList = ["a", "b", "c", "d", "e"]
#TestRandint = random.randint(0,4)
#print(TestRandint)
#TestRandint = random.randint(0,(len(TestList)-1))
#print(TestRandint)
C_Inf = input("Go on: ")
if C_Inf[-2]+C_Inf[-1] == "ar" or "er" or "ir":
    ToBeRemoved = C_Inf[-2]+C_Inf[-1]
    print(ToBeRemoved)
    print(C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1])
else: #Ignore this comment: same as 'elif C_Inf[-4]+C_Inf[-3]+C_Inf[-2]+C_Inf[-1] == "arse" or "erse" or "irse":'
    print(C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1])
    ToBeRemoved = C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1]
    print(ToBeRemoved)
time.sleep(1)
if C_Inf[-4]+C_Inf[-3]+C_Inf[-2]+C_Inf[-1] == "arse" or "erse" or "irse":
    print(C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1])
    ToBeRemoved = C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1]
    print(ToBeRemoved)
else:
    print(C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1])
    ToBeRemoved = C_Inf[-4] + C_Inf[-3] + C_Inf[-2] + C_Inf[-1]
    print(ToBeRemoved)
time.sleep(1)
if C_Inf[-1] == "r": 
    print("Rs_R_Us")
else:
    print("We_R_Us")