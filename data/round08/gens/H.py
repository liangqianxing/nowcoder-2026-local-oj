import random

t = random.randint(1, 5)
print(t)
for _ in range(t):
    n = random.randint(1, 10)
    x = random.randint(1, 20)
    a = [random.randint(1, 50) for _ in range(n)]
    print(n, x)
    print(*a)
