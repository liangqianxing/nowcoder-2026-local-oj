import random

k = random.randint(1, 4)
m = 1 << k
c = [random.randint(0, 5) for _ in range(m)]
if sum(c) == 0:
    c[random.randint(0, m - 1)] = 1
print(k)
print(*c)
