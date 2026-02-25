a = input("Введіть числа через пробіл: ").split()
n = int(input("Введіть N: "))

for i in range(n):
    x = a[len(a) - 1]
    a.remove(x)
    a.insert(0, x)

print("Результат:", a)

import random

a = []
b = []

for i in range(5):
    num = random.randint(1, 10)
    a.append(num)

for i in range(5):
    num = random.randint(1, 10)
    b.append(num)

print("Список 1:", a)
print("Список 2:", b)


c = []

for i in a:
    c.append(i)

for i in b:
    c.append(i)

print("Обидва списки:", c)


c = []

for i in a:
    if i not in c:
        c.append(i)

for i in b:
    if i not in c:
        c.append(i)

print("Без повторень:", c)


c = []

for i in a:
    if i in b and i not in c:
        c.append(i)

print("Спільні:", c)


c = []

for i in a:
    if i not in b:
        c.append(i)

for i in b:
    if i not in a:
        c.append(i)

print("Унікальні:", c)


c = []

c.append(min(a))
c.append(max(a))
c.append(min(b))
c.append(max(b))

print("Мін і Макс:", c)