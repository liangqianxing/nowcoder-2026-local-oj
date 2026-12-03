import random

def main():
    n = random.randint(1, 6)
    m = random.randint(1, 6)
    all_edges = [(u, n + v) for u in range(1, n + 1) for v in range(1, m + 1)]
    e = random.randint(0, len(all_edges))
    edges = random.sample(all_edges, e)
    q = random.randint(1, 5)
    print(n, m, e, q)
    for u, v in edges:
        print(u, v)
    for _ in range(q):
        t = random.randint(1, 4)
        print(t)
        for _ in range(t):
            x = random.randint(1, n + m)
            y = random.randint(0, 1)
            print(x, y)

if __name__ == "__main__":
    main()
