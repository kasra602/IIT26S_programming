import random
random.seed(1234)

ROCK = """    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)"""

PAPER = """     _______
---'    ____)____
           ______)
          _______)
         _______)
---.__________)"""

SCISSORS = """    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)"""

MOVES = ("", "rock", "paper", "scissors")
ARTWORKS = ("", ROCK, PAPER, SCISSORS)

class PLAYER:
    name = ""
    wins = 0
    losses = 0
    draws = 0

def showMenu():
    print("\nOptions:")
    print("1 - Rock")
    print("2 - Paper")
    print("3 - Scissors")
    print("0 - Quit game")
    return int(input("Your choice: "))

def playRound(human, bot, my_pick):
    bot_pick = random.randint(1, 3)
    hashes = "#" * 25

    print("Rock! Paper! Scissors! Shoot!\n")
    print(hashes)
    print(human.name + " chose " + MOVES[my_pick] + ".\n")
    print(ARTWORKS[my_pick])
    print(hashes)
    print(bot.name + " chose " + MOVES[bot_pick] + ".\n")
    print(ARTWORKS[bot_pick])
    print(hashes + "\n")

    if my_pick == bot_pick:
        print("Draw! Both players chose " + MOVES[my_pick] + ".")
        human.draws += 1
        bot.draws += 1
    elif (my_pick == 1 and bot_pick == 3) or (my_pick == 2 and bot_pick == 1) or (my_pick == 3 and bot_pick == 2):
        print(human.name + " " + MOVES[my_pick] + " beats " + bot.name + " " + MOVES[bot_pick] + ".")
        human.wins += 1
        bot.losses += 1
    else:
        print(bot.name + " " + MOVES[bot_pick] + " beats " + human.name + " " + MOVES[my_pick] + ".")
        bot.wins += 1
        human.losses += 1
    return None

def main():
    print("Program starting.")
    print("Welcome to the rock-paper-scissors game!")
    player_name = input("Insert player name: ")
    print("Welcome " + player_name + "!")
    print("Your opponent is RPS-3PO.")
    print("Game starts...")

    human = PLAYER()
    human.name = player_name
    bot = PLAYER()
    bot.name = "RPS-3PO"

    while True:
        pick = showMenu()
        if pick == 0:
            break
        elif pick >= 1 and pick <= 3:
            playRound(human, bot, pick)
        else:
            print("Invalid choice.")

    print("\nResults:")
    print(human.name + " - wins (" + str(human.wins) + "), losses (" + str(human.losses) + "), draws (" + str(human.draws) + ")")
    print(bot.name + " - wins (" + str(bot.wins) + "), losses (" + str(bot.losses) + "), draws (" + str(bot.draws) + ")")
    print("\nProgram ending.")
    return None

main()