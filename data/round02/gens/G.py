import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    n = random.randint(2, 50)
    l = random.randint(1, n - 1)
    r = random.randint(l, n - 1)
    print(l, r, n)
