import random

n = random.randint(1, 10)
print(n)
perm = list(range(1, n + 1))
random.shuffle(perm)
for i in range(1, n):
    p = random.randint(0, i - 1)
    print(perm[p], perm[i])
