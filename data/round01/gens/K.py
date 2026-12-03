import random
import math

def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def gen_simple_polygon(max_n=8):
    # Generate a convex polygon via Andrew's monotone chain (guaranteed simple, CCW, no collinear adjacent edges)
    while True:
        pts = set()
        k = random.randint(5, 15)
        while len(pts) < k:
            pts.add((random.randint(-20, 20), random.randint(-20, 20)))
        pts = sorted(pts)
        lower = []
        for p in pts:
            while len(lower) >= 2 and cross(lower[-2], lower[-1], p) <= 0:
                lower.pop()
            lower.append(p)
        upper = []
        for p in reversed(pts):
            while len(upper) >= 2 and cross(upper[-2], upper[-1], p) <= 0:
                upper.pop()
            upper.append(p)
        hull = lower[:-1] + upper[:-1]
        if 3 <= len(hull) <= max_n:
            return hull

T = random.randint(1, 2)
print(T)
for _ in range(T):
    P = gen_simple_polygon(8)
    Q = gen_simple_polygon(8)
    print(len(P), len(Q))
    for x, y in P:
        print(x, y)
    for x, y in Q:
        print(x, y)
