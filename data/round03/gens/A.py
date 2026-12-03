import random

n = random.randint(1, 10)
a = [random.randint(0, 1023) for _ in range(n)]
m = random.randint(1, 10)
print(n)
print(*a)
print(m)
for _ in range(m):
    t = random.randint(1, 3)
    x = random.randint(0, 1023)
    print(t, x)
