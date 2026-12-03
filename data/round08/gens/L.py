import random

t = random.randint(1, 5)
print(t)
for _ in range(t):
    n = random.randint(1, 10)
    m = random.randint(1, 10)
    p = list(range(1, n + 1))
    random.shuffle(p)
    print(n, m)
    print(*p)
    for _ in range(m):
        l = random.randint(1, n)
        r = random.randint(l, n)
        print(l, r)
