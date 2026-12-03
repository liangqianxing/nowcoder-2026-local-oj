import random

m = random.randint(2, 8)
s = [random.randint(1, 10) * 2 for _ in range(m)]
print(m)
print(*s)
