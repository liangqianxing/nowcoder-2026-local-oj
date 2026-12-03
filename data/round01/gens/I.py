import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(2, 8)
    max_m = n * (n - 1) // 2
    m = random.randint(n - 1, max_m)
    xs = [random.randint(-20, 20) for _ in range(n)]
    edges = set()
    # random spanning tree
    nodes = list(range(1, n + 1))
    random.shuffle(nodes)
    for i in range(1, n):
        u = nodes[i]
        v = nodes[random.randint(0, i - 1)]
        if u > v:
            u, v = v, u
        edges.add((u, v))
    while len(edges) < m:
        u = random.randint(1, n)
        v = random.randint(1, n)
        if u != v:
            if u > v:
                u, v = v, u
            edges.add((u, v))
    edges = list(edges)
    random.shuffle(edges)
    print(n, m)
    print(*xs)
    for u, v in edges:
        if random.randint(0, 1):
            print(u, v)
        else:
            print(v, u)
