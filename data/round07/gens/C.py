import random

x = random.randint(1, 5)
y = random.randint(1, 5)
z = random.randint(1, 5)
print(x, y, z)
total = x + y + z
ranks = list(range(1, total + 1))
random.shuffle(ranks)
r_rank = ranks[:x]
g_rank = ranks[x:x + y]
b_rank = ranks[x + y:]
for i in range(x):
    for j in range(y):
        row = []
        for k in range(z):
            tri = sorted([(r_rank[i], 'R'), (g_rank[j], 'G'), (b_rank[k], 'B')])
            row.append(tri[1][1])
        print(''.join(row))
