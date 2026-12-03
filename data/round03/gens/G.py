import random

n = random.randint(1, 6)
m = random.randint(1, 6)
vmax = max(1, (n * m) // 2)
print(n, m)
for _ in range(n):
    row = [random.randint(1, vmax) for _ in range(m)]
    print(*row)
