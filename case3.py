import random
import time
import json
import os

SAVE_FILE = 'save_file.json'
STATS_FILE = 'stats.json'

F_GREEN = "\033[1;32;40m"
F_RED = "\033[1;31;40m"
F_YELLOW = "\033[1;33;40m"
F_BOLD = "\033[1m"
F_END = "\033[0m"

def choose_difficulty(): #Настройка уровней сложности
    while True:
        print("\nВыберите уровень сложности:")
        print("1 - Легкий (1-50, 10 попыток")
        print("2 - Средний (1-100, 7 попыток")
        print("3 - Сложный (1-1000, 10 попыток")
        print("4 - Случайный выбор сложности")
        print("5 - Настраиваемый уровень сложности")

        choice = input("Введите номер уровня: ")

        if choice == "1":
            return 1, 50, 10
        elif choice == "2":
            return 1, 100, 7
        elif choice == "3":
            return 1, 1000, 10
        elif choice == "4":
            return random.randint(1, 3)
        elif choice == "5":
            min_num = int(input("Укажите минимальное число: "))
            max_num = int(input("Укажите максимальное число: "))
            attempts_left = int(input("Укажите количество попыток: "))
            return min_num, max_num, attempts_left
        else:
            print(f"{F_RED}Введите номер из меню!{F_END}")



def save_game(data): #Сохранение игры
    with open(SAVE_FILE, 'w') as file:
        json.dump(data, file)
    print("Игра сохранена.")

def load_game(): #Загрузка игры
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, 'r') as file:
            return json.load(file)
    return None

def save_stats(attempts, time_spent): #Сохранение статистики
    stats = []

    if os.path.exists(STATS_FILE):
        with open(STATS_FILE, 'r') as file:
            stats = json.load(file)

    stats.append({
        "attempts": attempts,
        "time": round(time_spent, 2)
    })
    with open(STATS_FILE, 'w') as file:
        json.dump(stats, file)

def show_stats(): #Просмотр статистики
    if not(os.path.exists(STATS_FILE)):
        print("Статистика отсутствует.")
        return
    with open(STATS_FILE, 'r') as file:
        stats = json.load(file)
    print("\nСтатистика прошлых игр: ")
    for i, game in enumerate(stats, 1):
        print(f"Игра {i}: попыток -  {game['attempts']}, время -  {game['time']} сек.")

def instructions(): #Инструкция
    print(f"""    В этой игре Вам предстоит угадать загаданное число.
    Что бы приступить к игре выберите соответствующую цифру из меню, далее желаемый уровень сложности.
    Для сохранения игры, напишите 'save'.
    Для выхода из инструкции отправьте любой символ в консоль.""")
    input()
    return



def play_game(): #Основная игры
    saved = load_game()

    if saved:
        choice = input("Есть сохраненная игра. Продолжить? (yes/no): ")
        if choice.lower() == "yes":
            secret_number = saved["secret"]
            min_num = saved["min"]
            max_num = saved["max"]
            attempts_left = saved["attempts"]
        else:
            min_num, max_num, attempts_left = choose_difficulty()
            secret_number = random.randint(min_num, max_num)
    else:
        min_num, max_num, attempts_left = choose_difficulty()
        secret_number = random.randint(min_num, max_num)

    start_time = time.time()

    while attempts_left > 0:
        print(f"\nУгадай число от {F_BOLD}{min_num}{F_END} до {F_BOLD}{max_num}{F_END}")
        print(f"Осталось попыток: {attempts_left}")

        user_input = input("Введите число или 'save' для сохранения: ")
        if user_input.lower() == "save":
            save_game({
                "secret": secret_number,
                "min": min_num,
                "max": max_num,
                "attempts": attempts_left
            })
            return

        try:
            guess = int(user_input)
            if guess < min_num or guess > max_num:
                print(f"{F_RED}Число вне диапозона!{F_END}")
                continue
            if guess == secret_number:
                time_spent = time.time() - start_time
                print(f"{F_GREEN}Поздравляю! Вы угадали число!{F_END}")
                save_stats(attempts_left, time_spent)
                return
            elif guess < secret_number:
                print(f"{F_RED}Слишком маленькое число.{F_END}")
            else:
                print(f"{F_RED}Слишком большое число.{F_END}")

            attempts_left -= 1

        except ValueError:
            print(f"{F_RED}Ошибка! Нужно ввести число.{F_END}")

    print(f"\n{F_RED}Вы проиграли. Загаданное число было: {secret_number}{F_END}")


while True:
    print(f"\n{F_YELLOW}--- МЕНЮ ---{F_END}")
    print("1 - Играть")
    print("2 - Статистика")
    print("3 - Инструкция")
    print("4 - Выход")

    choice = input("Выберите действие: ")

    if choice == "1":
        play_game()
    elif choice == "2":
        show_stats()
    elif choice == "3":
        instructions()
    elif choice == "4":
        print("До свидания!")
        raise SystemExit
    else:
        print(f"{F_RED}Ошибка! Нужно ввести число из меню.{F_END}")
