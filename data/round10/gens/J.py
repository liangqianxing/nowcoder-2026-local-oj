import random

def main():
    T = random.randint(1, 5)
    print(T)
    for _ in range(T):
        n = random.randint(1, 10)
        all_edges = [(u, v) for u in range(1, n + 1) for v in range(u + 1, n + 1)]
        m = random.randint(0, min(len(all_edges), 15))
        edges = random.sample(all_edges, m)
        print(n, m)
        for u, v in edges:
            if random.random() < 0.5:
                u, v = v, u
            print(u, v)

if __name__ == "__main__":
    main()
