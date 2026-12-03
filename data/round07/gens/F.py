import random

m = random.randint(1, 10)
d = random.randint(1, 6)
lim = (1 << d) - 1
A = [random.randint(0, lim) for _ in range(m)]
B = [random.randint(0, lim) for _ in range(m)]
t = random.randint(0, lim)
print(m, d)
print(*A)
print(*B)
print(t)
