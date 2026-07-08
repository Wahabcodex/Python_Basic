import random
def game():
    print("Your are Playing a game")
    score = random.randint(1, 100)
# Fatch the hiscore from the file
    with open("hiscore.txt") as f:
        hiscore = f.read()
        if(hiscore != ""):
            hiscore = int(hiscore)
        else:
            hiscore = 0
    print(f"Your score is {score}")
    if(score > hiscore):
        print("You have just broken the high score")
        with open("hiscore.txt", "w") as f:
            f.write(str(score))
    return score


game()    