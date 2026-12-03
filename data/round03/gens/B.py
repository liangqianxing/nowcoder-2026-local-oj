import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    n = random.randint(1, 10)
    m = random.randint(1, 15)
    c = random.randint(1, 5)
    b = random.randint(2, 20)
    a = random.randint(0, b - 1)
    print(n, m, c, a, b)
