import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(1, 8)
    t = [random.randint(1, 30) for _ in range(n)]
    x = [random.randint(1, 30) for _ in range(n)]
    print(n)
    print(*t)
    print(*x)
