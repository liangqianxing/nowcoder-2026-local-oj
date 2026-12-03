import random

n = random.randint(1, 10)
p = list(range(n))
random.shuffle(p)
print(n)
print(*p)
