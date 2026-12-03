import random

n = random.randint(1, 10)
q = random.randint(1, 10)
b = [random.randint(1, 20) for _ in range(n)]
print(n, q)
print(*b)
for _ in range(q):
    opt = random.randint(1, 2)
    if opt == 1:
        x = random.randint(1, n)
        y = random.randint(1, 20)
        print(1, x, y)
    else:
        l = random.randint(1, n)
        r = random.randint(l, n)
        print(2, l, r)
