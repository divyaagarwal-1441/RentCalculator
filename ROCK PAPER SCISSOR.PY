""" 
WORKFLOW OF PROJECT
1- Input from the user(Rock,Paper,Scissor)
2- Computer choice(using random)
3- Result


LOGIC

CASE-1
A - Rock
Rock - Rock = Tie
Rock - Paper = Paper wins
Rock - Scissor = Rock wins 

CASE-2
B - Paper
Paper - Paper = Tie
Paper - Rock = Paper wins
Paper - Scissor = Scissor wins 

CASE-3
C - Scissor
Scissor - Scissor = Tie
Scissor - Rock = Rock wins
Scissor - Paper= Scissor wins 

"""
import random 
item_list=["Rock" , "Paper" , "Scissor"]

user_input=input("Enter your move (Rock , Paper , Scissor) : ")
comp_input=random.choice(item_list)

print(f"User Input = {user_input}, Computer Input = {comp_input}") 

if user_input == comp_input:
    print("Both choose same: = Match Tie ")

elif user_input == "Rock" :
    if comp_input == "Paper":
        print("Paper covers Rock = Computer Win")
    else:
        print("Rock smashes Scissor = You Win")

elif user_input == "Paper" :
    if comp_input == "Scissor":
        print("Scissor cuts paper , Computer Win")
    else:
        print("Paper covers rock , You Win")

elif user_input == "Scissor" :
    if comp_input == "Paper":
        print("Scissor cuts paper , You Win")
    else:
        print("Rock smashes scissor , Computer Win")
