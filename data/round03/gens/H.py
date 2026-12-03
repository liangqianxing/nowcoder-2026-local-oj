import random

n = random.randint(1, 10)
print(n)
mode = random.randint(0, 2)
if mode == 0:
    a = [0] * n
elif mode == 1:
    p = random.randint(1, max(1, n // 2))
    base = [random.randint(0, 20) for _ in range(p)]
    a = [base[i % p] for i in range(n)]
else:
    a = [random.randint(0, 50) for _ in range(n)]
print(*a)
