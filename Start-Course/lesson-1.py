base = ["12345", "12346", "12347"]

pass_user = input("Enter a password for the user: ")

for i in base:
    if i == pass_user:
        print("You are correct")
    else:
        print("You are incorrect")
