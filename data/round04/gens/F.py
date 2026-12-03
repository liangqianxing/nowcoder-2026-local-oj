import random

n = random.randint(1, 10)
q = random.randint(1, 10)
a = [random.randint(1, 100) for _ in range(n)]
print(n, q)
print(*a)
for _ in range(q):
    l = random.randint(1, n)
    r = random.randint(l, n)
    print(l, r)
