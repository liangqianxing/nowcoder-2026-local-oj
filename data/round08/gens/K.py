import random

t = random.randint(1, 3)
print(t)
for _ in range(t):
    n = random.randint(1, 8)
    a = random.randint(1, 6)
    b = random.randint(1, 6)
    k = random.randint(0, n)
    print(n, a, b, k)
    for i in range(1, a + 1):
        p = 0 if i == 1 else random.randint(1, i - 1)
        c = random.randint(0, n)
        print(p, c)
    for i in range(1, b + 1):
        p = 0 if i == 1 else random.randint(1, i - 1)
        c = random.randint(0, n)
        print(p, c)
    for _ in range(n):
        x = random.randint(1, a)
        y = random.randint(1, b)
        w = random.randint(0, 50)
        print(x, y, w)
