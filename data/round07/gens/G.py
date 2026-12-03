import random

half = random.randint(1, 5)
n = half * 2
vals = [random.randint(1, 10) for _ in range(half)]
a = vals + vals
random.shuffle(a)
print(n)
print(*a)
