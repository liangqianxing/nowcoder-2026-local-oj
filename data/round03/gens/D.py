import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(1, 8)
    max_m = n * (n - 1) // 2
    m = random.randint(0, max_m)
    perm = list(range(1, n + 1))
    random.shuffle(perm)
    all_edges = [(perm[i], perm[j]) for i in range(n) for j in range(i + 1, n)]
    edges = random.sample(all_edges, m)
    a = [random.randint(0, 1) for _ in range(n)]
    print(n, m)
    for u, v in edges:
        print(u, v)
    print(*a)
