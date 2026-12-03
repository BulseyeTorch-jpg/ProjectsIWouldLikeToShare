import random, time
TestList = ["a", "b", "c", "d", "e"]
TestRandint = random.randint(0,4)
print(TestRandint)
TestRandint = 5
print(TestList[TestRandint])
TestRandint = random.randint(TestList[0],TestList[4])
print(TestRandint)
TestRandint = random.randint(0,-1)
print(TestRandint)
TestRandint = random.randint(TestList[0],TestList[-1])
print(TestRandint)