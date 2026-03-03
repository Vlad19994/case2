import math
import sys

Min_value = 1
Max_value = 1000

def get_number():

    while True:
        user_input = input(f"Введите положительное целое число от {Min_value} до {Max_value} или exit для выхода из программы: ")

        if user_input.lower() == "exit":
            print("Выход из программы")
            raise SystemExit

        try:
            number = int(user_input)

            if number < 0:
                print ("Ошибка. Число не должно быть отрицательным.")
            elif number == 0:
                print ("Ошибка. Число не должно быть 0.")
            elif number > Max_value:
                print ("Ошибка. Введено число больше допустимого.")
            else:
                return number
        except ValueError:
            print ("Ошибка. Введите число.")

def calculate_factorial(number):
    return math.factorial(number)

def ask_restart():
    answer = input("Хотите ввести другое число? (y/n)?: ").lower()
    if answer in ("y", "yes"):
        main()
    else:
        print("До свидания!")
        sys.exit()

def main():
    print ("Вычисление факториала")

    number = get_number()
    result = calculate_factorial(number)

    print (f"Факториал числа {number} равен {result}.")

    ask_restart()

if __name__ == "__main__":
    main()