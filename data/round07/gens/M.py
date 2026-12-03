import random

n = random.randint(3, 10)
edges = set()
deg = [0] * (n + 1)
# Hamiltonian cycle guarantees connected, deg >= 2, and a valid route
for i in range(1, n + 1):
    u, v = i, (i % n) + 1
    if u > v:
        u, v = v, u
    edges.add((u, v))
    deg[u] += 1
    deg[v] += 1

extra = random.randint(0, min(5, n * (n - 1) // 2 - len(edges)))
for _ in range(extra):
    u = random.randint(1, n)
    v = random.randint(1, n)
    if u == v:
        continue
    if u > v:
        u, v = v, u
    if (u, v) in edges:
        continue
    new_m = len(edges) + 1
    new_delta = max(max(deg), deg[u] + 1, deg[v] + 1)
    if new_m * new_delta <= 300:
        edges.add((u, v))
        deg[u] += 1
        deg[v] += 1

print(n, len(edges))
for u, v in sorted(edges):
    w = random.randint(1, 50)
    print(u, v, w)
