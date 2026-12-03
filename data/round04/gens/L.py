import math
import random

def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def convex_hull(pts):
    pts = sorted(set(pts))
    if len(pts) < 3:
        return pts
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
    return lower[:-1] + upper[:-1]

def gen_polygon():
    while True:
        k = random.randint(3, 8)
        r = random.randint(5, 15)
        pts = []
        base_ang = random.uniform(0, 2 * math.pi)
        for i in range(k):
            ang = base_ang + 2 * math.pi * i / k + random.uniform(-0.2, 0.2)
            rad = r + random.uniform(-1.5, 1.5)
            pts.append((int(round(rad * math.cos(ang))), int(round(rad * math.sin(ang)))))
        hull = convex_hull(pts)
        if len(hull) < 3:
            continue
        ok = True
        for i in range(len(hull)):
            a = hull[i]
            b = hull[(i + 1) % len(hull)]
            if a[0] * b[1] - a[1] * b[0] <= 0:
                ok = False
                break
        if ok:
            return hull

T = random.randint(1, 3)
print(T)
for _ in range(T):
    poly = gen_polygon()
    n = len(poly)
    m = random.randint(1, 8)
    pts = [(random.randint(-20, 20), random.randint(-20, 20), random.randint(1, 20)) for _ in range(m)]
    total_a = sum(a for _, _, a in pts)
    W = random.randint(1, total_a)
    print(n, m, W)
    for x, y in poly:
        print(x, y)
    for x, y, a in pts:
        print(x, y, a)
