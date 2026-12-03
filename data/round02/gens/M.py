import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    n = random.randint(1, 15)
    max_m = n * (n - 1) // 2
    m = random.randint(0, max_m)
    print(n, m)
