import random

def main():
    n = random.randint(2, 10)
    print(n)
    nodes = list(range(1, n + 1))
    random.shuffle(nodes)
    edges = []
    for i in range(1, n):
        u = nodes[i]
        v = nodes[random.randint(0, i - 1)]
        if random.random() < 0.5:
            u, v = v, u
        edges.append((u, v))
    random.shuffle(edges)
    for u, v in edges:
        print(u, v)

if __name__ == "__main__":
    main()
