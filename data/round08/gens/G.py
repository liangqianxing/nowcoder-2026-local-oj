import random

while True:
    a = random.randint(1, 10)
    b = random.randint(1, 10)
    if a + b - 1 > 1:
        break
c = random.randint(1, a + b - 2)
print(a, b, c)
