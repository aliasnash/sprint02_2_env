from random import randint


number = randint(1, 100)
print('Введите число:')

while True:
    guess = int(input())

    if guess > number:
        print('Ваше число больше того, что загадано')
        continue

    elif guess < number:
        print('Ваше число меньше того, что загадано')
        continue

    elif guess == number:
        print('Отличная интуиция! Вы угадали число :)')
        break