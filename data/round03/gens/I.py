import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(2, 10)
    a = [random.randint(0, 30) for _ in range(n)]
    print(n)
    print(*a)
