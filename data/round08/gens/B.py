import random

t = random.randint(1, 5)
print(t)
for _ in range(t):
    n = random.randint(1, 10)
    m = random.randint(1, n)
    a = random.sample(range(1, 30), m)
    print(n, m)
    print(*a)
