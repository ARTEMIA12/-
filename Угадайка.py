import random

a = random.randint(1, 10)
b = 3

print("Я загадав число від 1 до 10. Вгадай його! У тебе 3 спроби.")

for i in range(b):
    guess = int(input("Введи число: "))
    
    if guess == a:
        print("Вітаю! Ви вгадали число!")
        break
    elif guess < a:
        print("Більше")
    else:
        print("Менше")
else:
    print(f"Ви не вгадали. Загадане число було {a}.")
