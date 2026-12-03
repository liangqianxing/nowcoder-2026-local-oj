import random

n = random.randint(1, 10)
q = random.randint(1, 10)
print(n, q)
for i in range(2, n + 1):
    p = random.randint(1, i - 1)
    print(p, i)
for _ in range(q):
    u = random.randint(1, n)
    v = random.randint(1, n)
    print(u, v)
