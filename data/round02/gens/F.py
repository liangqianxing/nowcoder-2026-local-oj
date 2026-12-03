import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(3, 10)
    print(n)
    nodes = list(range(1, n + 1))
    random.shuffle(nodes)
    for i in range(1, n):
        u = nodes[i]
        v = nodes[random.randint(0, i - 1)]
        w = random.randint(0, 20)
        if random.randint(0, 1):
            print(u, v, w)
        else:
            print(v, u, w)
