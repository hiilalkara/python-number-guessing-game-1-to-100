import random
number = random.randint(1,100)
rightToTry = 5

while rightToTry > 0:
    rightToTry -= 1
    guess = int(input('Input your guess: '))

    if number == guess:
        print('Congratulations, you guessed the number!')
    elif number > guess:
        print('Enter a higher guess!')
    else: 
        print('Enter a lower guess!')

    if rightToTry == 0:
        print(f'Your attempts have run out. The number was: {number}')