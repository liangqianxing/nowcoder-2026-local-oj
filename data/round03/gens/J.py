import random

n = random.randint(2, 10)
q = random.randint(0, 10)
p = [0, 0] + [random.randint(1, i - 1) for i in range(2, n + 1)]
anc = {1: []}
for i in range(2, n + 1):
    anc[i] = anc[p[i]] + [p[i]]

print(n, q)
for i in range(2, n + 1):
    print(p[i])
for _ in range(q):
    u = random.randint(2, n)
    v = random.choice(anc[u])
    print(u, v)
