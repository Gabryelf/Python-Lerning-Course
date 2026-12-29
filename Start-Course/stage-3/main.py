import random

secret_number = random.randint(1,100)
attemts = 0
max_attemts = 5
is_run = True
record = 0

while is_run:
    while attemts != max_attemts:
        print(f"Начало раунда {attemts + 1} из {max_attemts}")
        answer = int(input("Угадайте число от 1 до 100 : "))
        if secret_number == answer:
            print("=" * 45)
            print("Молодец! Ты угадал!")
            print("=" * 45)
            record += 1
        else:
            print("Не верно!")
            attemts += 1
            if attemts == max_attemts:
                print(f"Секретно число было {secret_number} !")
                print("=" * 45)
                has_exit = input("Вы хотите продолжить? да/нет :")
                print("=" * 45)
                if has_exit == "да":
                    attemts = 0
                    break
                else:
                    is_run = False
                    break
            if secret_number > answer:
                print(f"Секретное число больше {answer}!")
            else:
                print(f"Секретное число меньше {answer}!")

print("Игра закончена! До свидания!")
print(f"Ваш рекорд побед {record} !")
        
