import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    n = random.randint(1, 10)
    k = random.randint(1, n)
    a = [random.randint(1, 50) for _ in range(n)]
    print(n, k)
    print(*a)
