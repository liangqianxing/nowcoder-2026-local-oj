import random

n = random.randint(1, 8)
p = list(range(1, n + 1))
random.shuffle(p)
print(n)
print(*p)
