import random

rock = 'Rock'
paper = 'Paper'
scissors = 'Scissors'

playr_choose = input("Choose (r)ock, (p)aper or (s)cissors.")

if playr_choose == "r":
    playr_choose = rock
elif playr_choose == "p":
    playr_choose = paper
elif playr_choose == "s":
    playr_choose = scissors
else:
    raise SystemExit("Invalid command! Try again!")

pc_choose = random.randint(1, 3)
pc_move = ""

if pc_choose == 1:
    pc_move = rock
elif pc_choose == 2:
    pc_move = paper
elif pc_choose == 3:
    pc_move = scissors

print('Player:', playr_choose)
print('PC:', pc_move)

if (playr_choose == rock and pc_move == scissors) or (playr_choose == scissors and pc_move == paper) or (playr_choose == paper and pc_move == rock):
    print("You win!")
elif playr_choose == pc_move:
    print("Draw!")
else:
    print("You lose!")

