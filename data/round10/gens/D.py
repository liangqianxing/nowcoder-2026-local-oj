import random

def main():
    T = random.randint(1, 5)
    print(T)
    chars = ['a', 'b', 'c', 'd', '?', '?', '?']
    for _ in range(T):
        n = random.randint(3, 10)
        s = ''.join(random.choice(chars) for _ in range(n))
        print(n)
        print(s)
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
