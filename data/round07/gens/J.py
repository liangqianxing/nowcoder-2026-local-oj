import random

t = random.randint(1, 3)
print(t)
for _ in range(t):
    n = random.randint(1, 10)
    q = random.randint(1, 6)
    print(n, q)
    a = [random.randint(-20, 20) for _ in range(n)]
    print(*a)
    for i in range(2, n + 1):
        p = random.randint(1, i - 1)
        print(p, i)
    for _ in range(q):
        k = random.randint(0, n)
        vs = random.sample(range(1, n + 1), k)
        print(k, *vs) if k > 0 else print(0)
