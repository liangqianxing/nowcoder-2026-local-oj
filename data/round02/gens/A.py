import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    N = random.randint(1, 10)
    M = random.randint(1, 10)
    q = random.randint(2, 100)
    p = random.randint(1, q - 1)
    print(N, M, p, q)
