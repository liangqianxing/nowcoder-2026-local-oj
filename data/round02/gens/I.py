import random

n = random.randint(1, 10)
print(n)
for _ in range(n):
    while True:
        x = random.randint(-100, 100)
        y = random.randint(-100, 100)
        z = random.randint(-100, 100)
        if x != 0 or y != 0 or z != 0:
            print(x, y, z)
            break

q = random.randint(1, 10)
print(q)
for _ in range(q):
    a = random.randint(-100, 100)
    b = random.randint(-100, 100)
    c = random.randint(-100, 100)
    l = random.randint(1, n)
    r = random.randint(l, n)
    print(a, b, c, l, r)
