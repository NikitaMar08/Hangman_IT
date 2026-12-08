from time import *
from random import *
import os, shutil
def center(text: str) -> str:
    width = shutil.get_terminal_size().columns
    return text.center(width)
def game():
    permition_letters = "йцукенгшщзхъфывапролджэячсмитьбю"
    used_letters = []
    list_of_words = {}
    score = 0
    attempts = 6

    try:
        file = open("hangman.txt", "r", encoding="utf-8")
    except:
        print("Файл hangman.txt не найден в папке проекта!")
        sleep(2)
        return -1
    a = file.readlines()
    file.close()

    for line in a:
        if line != '\n':
            sr = line.split("-")
            list_of_words[sr[0].strip()] = sr[1].strip("\n").strip(" ")

    random_num = randint(1, len(list_of_words))
    guess_word = list(list_of_words.keys())[random_num - 1].lower()
    description = list(list_of_words.values())[random_num - 1]
    dash_word = ["-" for _ in range(len(guess_word))]

    while (attempts != 0 and score != len(guess_word)):
        os.system('cls')
        print(center("Hangman IT edition\n"))
        print(*dash_word)

        print("— " + description)

        print(f"\nОсталось попыток: {attempts}")

        print("Введите букву: ")
        l = input().lower()

        if l not in permition_letters:
            print("Используйте только буквы русского алфавита")
            sleep(2)
            continue
        if l in used_letters:
            print("Вы уже вводили эту букву")
            sleep(2)
            continue
        if l in guess_word:
            print("Верно!")
            sleep(2)
            for i, char in enumerate(guess_word):
                if char == l:
                    dash_word[i] = char
                    score += 1
            used_letters.append(l)
        else:
            print("Неверно!")
            sleep(2)
            attempts -= 1
            used_letters.append(l)

    os.system('cls')
    if attempts == 0:
        print("К сожалению, вы проиграли :(")
        print(f"{guess_word} - {description}")
        return 0
    if score == len(guess_word):
        print("Вы выиграли!!!")
        print(f"{guess_word} - {description}")
        return 0

while (True):
    r = game()
    match r:
        case -1:
            break
        case 0:
            print("Хотите ещё сыграть? [Y?N]")
            ans = input()
            if ans == "Y":
                print("Решение принято")
                sleep(2)
                continue
            else:
                break