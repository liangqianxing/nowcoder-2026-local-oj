import random

n = random.randint(2, 10)
x = random.randint(1, n)
p = list(range(1, n + 1))
q = list(range(1, n + 1))
random.shuffle(p)
random.shuffle(q)
print(n, x)
print(*p)
print(*q)
