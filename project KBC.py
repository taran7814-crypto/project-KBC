print("********welcome to the Marvel KBC Quiz********\n")

question_1="Q1 who was killed by Loki in the Avengers?\n\nA: Maria Hill\nB: Nick Fury\nC: Agent Coulson\nD: Doctor Erik Selvig"
question_2="Q2 what is the name of Black Panther's sister? \n \n A: Shuri \n B: Nakia \n C: Romanda \n D: Okoye"
question_3="Q3 who is the GOD of hammer?\n\nA: Loki\nB: Thor\nC: Tony Stark"
question_4="Q4 what is Captain America's shield made of?\n\nA: Vibranium\nB: Carbonadium\nC:Steel"
score=0
print("your winning money is:",score,"\n")
print(question_1)
user=str(input("Enter your choice"))
if(user=="C" or user=="c"):
    print("correct answere")
    score+=1000
    print("your winning money is:",score,"\n")
else:
    print("wrong answere")
    score-=100
    print("your winning money is:",score,"\n")

print(question_2)
user=str(input("Enter your choice"))
if(user=="C" or user=="c"):
    print("correct answere")
    score+=10000
    print("your winning money is:",score,"\n")
else:
    print("wrong answere")
    score-=500
    print("your winning money is:",score,"\n")

print(question_3)
user=str(input("Enter your choice"))
if(user=="B" or user=="b"):
    print("correct answere")
    score+=100000
    print("your winning money is:",score,"\n")
else:
    print("wrong answere")
    score-=1000
    print("your winning money is:",score,"\n")

print(question_4)
user=str(input("Enter your choice"))
if(user=="A" or user=="a"):
    print("correct answere")
    score+=100000
    print("your take home money is:",score,"\n")
else:
    print("wrong answere")
    score-=1000
    print("your take home money is:",score,"\n")









