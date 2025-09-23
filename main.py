# Snake vs Water → 🐍 Snake wins (kyunki snake paani pee leta hai).

# Water vs Gun → 💧 Water wins (kyunki gun paani me bekaar ho jaati hai).

# Gun vs Snake → 🔫 Gun wins (kyunki gun se snake mar jaata hai).

# Agar dono same choose kare → Draw.
import random

player1 = input('player 1 enter your choice: ').lower()
# computer = input('player 2 enter your choice: ').lower()
computer = random.choice(("snake","water","gun"))
print(f"tune chuna {player1}")
print(f"computer ne chuna {computer}")

if player1 == "snake" and computer == "water":      #water vs snack
    print('player1 wins 🐍')
elif player1 == "water" and computer == "snake":            #water vs snack
    print('computer wins 🐍')
elif player1 == "snake" and computer == "snake":             #water vs snack
    print('its a draw 😒')        
elif player1 == "water" and computer == "water":             #water vs snack
    print('its a draw 😒')     
elif player1 == "water" and computer == "gun":                #watervsgun
    print('player1 wins 💦')
elif player1 == "gun" and computer == "water":                 #watervsgun
    print('computer wins 💦')     
elif player1 == "gun" and computer == "gun":                     #watervsgun
    print('its a draw 😒')     
elif player1 == "gun" and computer == "snake":                #gunvsnake
    print('player1 wins 🔫')
elif player1 == "snake" and computer == "gun":                 #gunvsnake
    print('computer wins 🔫') 
else:
    print('galat choice hai mittar😡, teri fielding lag chuki hai☠️')                        