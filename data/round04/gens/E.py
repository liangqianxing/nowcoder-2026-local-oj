import random

T = random.randint(1, 2)
print(T)
for _ in range(T):
    n = random.randint(2, 6)
    max_m = min(12, n * (n - 1))
    m = random.randint(n, max_m)
    q = random.randint(1, 5)
    perm = list(range(1, n + 1))
    random.shuffle(perm)
    edges = []
    used = set()
    for i in range(n):
        u = perm[i]
        v = perm[(i + 1) % n]
        w = random.randint(2, 20)
        edges.append((u, v, w))
        used.add((u, v))
    candidates = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1) if u != v and (u, v) not in used]
    for u, v in random.sample(candidates, m - n):
        w = random.randint(2, 20)
        edges.append((u, v, w))
    print(n, m, q)
    for u, v, w in edges:
        print(u, v, w)
    for _ in range(q):
        k = random.randint(1, m)
        w = edges[k - 1][2]
        x = random.randint(1, w - 1)
        print(k, x)
