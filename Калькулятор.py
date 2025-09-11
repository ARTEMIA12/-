a = float(input("Введіть перше число (a): "))
b = float(input("Введіть друге число (b): "))
c = input("Введіть математичну дію (+, -, *, /, **): ")

if c == '+':
    print(f"Результат: {a + b}")
elif c == '-':
    print(f"Результат: {a - b}")
elif c == '*':
    print(f"Результат: {a * b}")
elif c == '/':
    if b == 0:
        print("Ділення на нуль неможливе.")
    else:
        print(f"Результат: {a / b}")
elif c == '**':
    if b == 0:
        print("Результат: 1")
    else:
        print(f"Результат: {a ** b}")
else:
    print("Невідома операція")
