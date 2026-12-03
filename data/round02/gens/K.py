import random

n = random.randint(3, 8)
m = random.randint(n - 1, min(15, n * (n - 1) // 2 + 2))
T_val = random.randint(1, 50)
print(n, m, T_val)

edges = []
nodes = list(range(1, n + 1))
random.shuffle(nodes)
for i in range(1, n):
    u = nodes[i]
    v = nodes[random.randint(0, i - 1)]
    edges.append((u, v))
while len(edges) < m:
    u, v = random.sample(range(1, n + 1), 2)
    edges.append((u, v))
random.shuffle(edges)
for u, v in edges:
    print(u, v)

k = random.randint(1, min(m, 5))
print(k)
ws = random.sample(range(1, m + 1), k)
for w in ws:
    print(w, random.randint(1, 100))

q = random.randint(1, 5)
print(q)
for _ in range(q):
    x = random.choice(ws)
    y = random.randint(1, 100)
    print(x, y)
    L = random.randint(1, 5)
    print(L)
    for _ in range(L):
        a = random.randint(1, n)
        b = random.randint(1, n)
        print(a, b)
