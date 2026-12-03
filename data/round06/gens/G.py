import random

def gen_deg3_connected(n):
    deg = [0] * (n + 1)
    edges = set()
    order = list(range(1, n + 1))
    random.shuffle(order)
    # Build a spanning tree with max degree <= 3
    for i in range(1, n):
        u = order[i]
        candidates = [order[j] for j in range(i) if deg[order[j]] < 3]
        v = random.choice(candidates)
        a, b = (u, v) if u < v else (v, u)
        edges.add((a, b))
        deg[u] += 1
        deg[v] += 1
    # Optionally add extra edges while keeping simple graph and deg <= 3
    extra_target = random.randint(0, (3 * n) // 2 - (n - 1))
    for _ in range(extra_target):
        cands = [u for u in range(1, n + 1) if deg[u] < 3]
        if len(cands) < 2:
            break
        pairs = []
        for i in range(len(cands)):
            for j in range(i + 1, len(cands)):
                a, b = cands[i], cands[j]
                if a > b:
                    a, b = b, a
                if (a, b) not in edges:
                    pairs.append((a, b))
        if not pairs:
            break
        a, b = random.choice(pairs)
        edges.add((a, b))
        deg[a] += 1
        deg[b] += 1
    return list(edges)

def main():
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(2, 8)
        edges = gen_deg3_connected(n)
        m = len(edges)
        k = random.randint(1, n - 1)
        special = random.sample(range(1, n + 1), k)
        print(n, m, k)
        for u, v in edges:
            print(u, v)
        print(" ".join(map(str, special)))

if __name__ == "__main__":
    main()
