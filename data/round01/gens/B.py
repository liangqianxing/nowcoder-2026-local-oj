import random

M = 100000
n = random.randint(1, 8)
radii = random.sample(range(1, 50), n)
arcs = []
for r in radii:
    d1 = random.randint(0, M - 1)
    d2 = random.randint(0, M - 1)
    arcs.append((r, d1, d2))

def sample_on_arc(d1, d2):
    if d1 <= d2:
        return random.randint(d1, d2)
    else:
        span = (M - d1) + d2 + 1
        off = random.randint(0, span - 1)
        return (d1 + off) % M

s_arc = random.choice(arcs)
t_arc = random.choice(arcs)
rs, ds = s_arc[0], sample_on_arc(s_arc[1], s_arc[2])
rt, dt = t_arc[0], sample_on_arc(t_arc[1], t_arc[2])

print(n, rs, ds, rt, dt)
for r, d1, d2 in arcs:
    print(r, d1, d2)
