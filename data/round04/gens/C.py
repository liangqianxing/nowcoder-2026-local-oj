import random

n = random.randint(1, 8)
m = random.randint(1, 6)
print(n, m)
for _ in range(n):
    d = [random.randint(1, 20) for _ in range(m)]
    s = "".join(random.choice("AR") for _ in range(m))
    print(*d, s)
