import random

def main():
    n = random.randint(2, 10)
    s, t = random.sample(range(1, n + 1), 2)
    others = [x for x in range(1, n + 1) if x != s and x != t]
    random.shuffle(others)
    k = random.randint(0, len(others))
    path = [s] + others[:k] + [t]
    edge_set = set()
    for i in range(len(path) - 1):
        edge_set.add((path[i], path[i + 1]))
    max_edges = min(n * (n - 1), 20)
    target_m = random.randint(len(edge_set), max_edges)
    all_pairs = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1) if u != v and (u, v) not in edge_set]
    random.shuffle(all_pairs)
    for u, v in all_pairs[:target_m - len(edge_set)]:
        edge_set.add((u, v))
    edges = list(edge_set)
    random.shuffle(edges)
    print(n, len(edges), s, t)
    for u, v in edges:
        w = random.randint(1, 50)
        print(u, v, w)

if __name__ == "__main__":
    main()
