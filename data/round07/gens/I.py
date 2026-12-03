import random

n = random.randint(2, 10)
edges = []
deg = [0] * (n + 1)
for i in range(2, n + 1):
    p = random.randint(1, i - 1)
    edges.append((p, i))
    deg[p] += 1
    deg[i] += 1
leaves = [u for u in range(2, n + 1) if deg[u] == 1]
random.shuffle(leaves)
print(n)
for u, v in edges:
    print(u, v)
print(len(leaves))
for u in leaves:
    if random.random() < 0.4:
        b = 0
    elif random.random() < 0.7:
        b = random.choice(leaves)
    else:
        b = random.randint(1, n)
    print(u, b)
