import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    n = random.randint(1, 10)
    a = [random.randint(0, 63) for _ in range(n)]
    print(n)
    print(*a)
