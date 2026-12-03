import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    n = random.randint(2, 5)
    a, b = random.sample(range(1 << n), 2)
    print(n, a, b)
