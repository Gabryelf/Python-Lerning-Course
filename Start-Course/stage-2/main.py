
import random

var = input("Выбери орел или решка  ")

res = random.randint(0, 1)
res = 'орел' if res == 1 else 0
print("Victory!") if var == res else print("Defeat!")

print(res)
