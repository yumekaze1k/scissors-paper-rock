import random

def play_spr():
    choices = ["scissors", "paper", "rock"]

    while True:
        mistakes=0

        while True:
            player = input("choose rock, paper or scissors: ").lower()
            if player in choices:
                break
            
    
               
            
        
            elif player=="nigger":
                print("come on man thats racist")
            elif player=="i choose you baby girl":
                print("AIGHT BET")
            elif player=="henry":
                print("henry aint doin shit")
            elif player=="the big h":
                print("oh shittings im coooked")
            elif player=="israel blast":
                print("i press f to parry")
            elif player=="mao zedong":
                print("can i crack?")
            elif player=="junqian zhou":
                print("你好 你係咪一個大黑人")
                return
            else: 
                 print("schizier than yihzier choose an actual option")
    
                    
                                                        


        computer = random.choice(choices)
        print(f"you chose {player}, computer chose {computer}")

        if player == computer:
                print("redundant minds think alike")
        elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):
                print("you win! all skill btw")
                break
                
        else:
            print("loser you lost to a clanker")
play_spr()
