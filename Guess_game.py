import random

print("\n-----------------------\n")
print("This is a Guess Game between 1 to 100")
target = int(random.randrange(0, 100))
guesses = 0
max_guess_no = 5
print("you only get 5 guess to get correct number\n")

def check(target):
    if target % 2 == 0 or target % 3 == 0 or target % 5 == 0:
        print("Hint: The target number is divisible by 2, 3 or 5")
    else:
        return print("Hint: The target number is not divisible by 2, 3 or 5")

def check_range(num):
    if 0 < target <= 25:
        print("The number is within (1-25). Try again! \n")
    elif 26 <= target <= 50:
        print("The number is within (26-50). Try again! \n")
    elif 51 <= target <= 75:
        print('The number is within (51-75). Try again! \n')
    else:
        print("The number is within (76-100). Try again! \n")
    return num

def guess(last_guess):
    if last_guess == target:
        return print("You won the game!")
    else:
        return print('better luck next time !!!')

last_guess = None
game_won = False

for i in range(max_guess_no):
    while True:
        try:
            num = int(input('Enter your guess: '))
            if 0<= num <= 100:
                break
            else:
                print("Please enter a number between 1 to 100")
        except ValueError:
            print("Please enter an integer number")


    print(f"your {i+1} no guess is- {num}")
    last_guess = num

    if num == target:
        print("You guessed correctly!")
        print("--------------------\n")
        game_won = True
        break
    else:
        check(target)
        check_range(target)

    guesses += 1
    print(f"you have {max_guess_no - (i + 1)} guesses left\n")

if not game_won:
    guess(last_guess)

print(f"The correct guess number is {target}")



