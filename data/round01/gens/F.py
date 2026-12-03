import random

n = random.randint(1, 10)
k = random.randint(0, n - 1)
x = random.randint(0, n - 1)
p = list(range(n))
random.shuffle(p)
print(n, k, x)
print(*p)
