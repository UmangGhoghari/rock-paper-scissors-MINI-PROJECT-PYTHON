# Rock Paper....By Umang
#insta : umang.66
#insta : thelatenightcoder

import random


comp_dict = {1: "Rock", 2: "Paper", 3: "Scissor"}


comp = random.choice([1, 2, 3])  # Rock 1 Paper 2 Scissor 3

player = int(input("Enter (1:Rock) (2:Paper) (3:Scissor)\n"))

print(f"Bot Selected: {comp_dict[comp]}")
print(f"You Selected: {comp_dict[player]}")

if player not in comp_dict:
    print("Kindly Select from The List")

if comp == player:
    print("Its Draw")

if comp == 1 and player == 2:
    print("Player is Winner ! Yeah ")
if comp == 1 and player == 3:
    print("Bot is Winner ! Yeah ")

if comp == 2 and player == 1:
    print("Bot is Winner ! Yeah ")

if comp == 2 and player == 3:
    print("Player is Winner ! Yeah ")

if comp == 3 and player == 1:
    print("Player is Winner ! Yeah ")
if comp == 3 and player == 2:
    print("Bot is Winner ! Yeah ")


print("Thank You")
