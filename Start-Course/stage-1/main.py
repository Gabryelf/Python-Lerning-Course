
base = ["12345", "12346", "12347"]
is_run = True

while is_run:
    pass_user = input("Введите пароль  ")
    for item in base:
        if item == pass_user:
            print("Пароль верен!")
            is_run = False
            break


