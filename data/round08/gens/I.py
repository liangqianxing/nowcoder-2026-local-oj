import random

t = random.randint(1, 5)
print(t)
for _ in range(t):
    n = random.randint(1, 6)
    m = random.randint(1, 20)
    a = [random.randint(1, 30) for _ in range(2 * n)]
    print(n, m)
    print(*a)
