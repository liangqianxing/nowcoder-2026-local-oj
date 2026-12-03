import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(2, 10)
    s = random.randint(1, n)
    t = random.randint(1, n)
    p = [random.randint(1, i - 1) for i in range(2, n + 1)]
    print(n, s, t)
    print(*p)
