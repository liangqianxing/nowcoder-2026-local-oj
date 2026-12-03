import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(1, 5)
    m = random.randint(1, 5)
    vals = random.sample(range(1, 100), n * m)
    print(n, m)
    for i in range(n):
        print(*vals[i * m:(i + 1) * m])
    q = random.randint(1, 10)
    print(q)
    for _ in range(q):
        print(random.randint(1, n), random.randint(1, m))
