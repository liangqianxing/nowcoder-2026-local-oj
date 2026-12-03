import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(2, 8)
    max_m = min(15, n * (n - 1) // 2)
    m = random.randint(n - 1, max_m)
    L = random.randint(1, 8)
    edges = set()
    for i in range(2, n + 1):
        p = random.randint(1, i - 1)
        edges.add((p, i))
    all_pairs = [(u, v) for u in range(1, n + 1) for v in range(u + 1, n + 1) if (u, v) not in edges]
    for u, v in random.sample(all_pairs, m - (n - 1)):
        edges.add((u, v))
    edge_list = list(edges)
    random.shuffle(edge_list)
    seq = [random.randint(1, n) for _ in range(L)]
    print(n, m, L)
    for u, v in edge_list:
        print(u, v)
    print(*seq)
