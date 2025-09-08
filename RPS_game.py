"""
rock vs paper -> paper win
rock vs scissor ->rock win
paper vs sciccor -> sciccor win
"""
import random as r

l = ["rock","paper","scissor"]

while True:
    uCount = 0
    cCount = 0
    uc = int(input('''Game Start..
                   1 Yes
                   2 NO | Exit
                   '''))
    if uc == 1:
        for i in range(1,6):
            
            userInput = int(input('''
                    1 Rock
                    2 Scissor
                    3 Paper
            '''))
            if userInput == 1:
                uChoice = "rock"
            elif userInput == 2:
                uChoice ="scissor"
            elif userInput == 3:
                uChoice = "paper"
            computer = r.choice(l)
            if computer == uChoice:
                print("Computer Choice :- ",computer)
                print("User Choice :-", uChoice)
                print("Game Draw!!")
                uCount = uCount + 1
                cCount = cCount + 1
            elif (uChoice == "rock" and computer == "scissor") or (uChoice == "scissor" and computer == "paper") or (uChoice == "paper" and computer == "rock"):
                print("You win!!")
                print("Computer Choice :- ",computer)
                print("User Choice :-", uChoice)
                uCount = uCount + 1
            else :
                print("Computer Choice :- ",computer)
                print("User Choice :-", uChoice)
                print("Computer Win!!")
                cCount =cCount + 1
        
        if uCount == cCount:
            print("Final Game Draw??")
            print(f"User Score :- {uCount}")
            print(f"Computer Score :- {cCount}")
        elif cCount < uCount:
            print("You Win!! The Game")
            print(f"User Score :- {uCount}")
            print(f"Computer Score :- {cCount}")
        else :
            print("Final Computer Win!! The Game")
            print(f"User Score :- {uCount}")
            print(f"Computer Score :- {cCount}")
           
    else :
        break
