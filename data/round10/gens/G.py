import random

def cross(o, a, b):
    return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])

def gen_poly():
    kind = random.choice([1, 2, 3, 3, 3])
    if kind == 1:
        return [(random.randint(0, 30), random.randint(0, 30))]
    if kind == 2:
        p1 = (random.randint(0, 30), random.randint(0, 30))
        while True:
            p2 = (random.randint(0, 30), random.randint(0, 30))
            if p2 != p1:
                return [p1, p2]
    while True:
        pts = list({(random.randint(0, 30), random.randint(0, 30)) for _ in range(random.randint(4, 12))})
        pts.sort()
        if len(pts) < 3:
            continue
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
        if len(hull) >= 3:
            return hull

def main():
    T = random.randint(1, 4)
    print(T)
    for _ in range(T):
        A = gen_poly()
        B = gen_poly()
        q = random.randint(1, 6)
        print(len(A), len(B), q)
        print(*[c for p in A for c in p])
        print(*[c for p in B for c in p])
        for _ in range(q):
            if random.random() < 0.5:
                pa = random.choice(A)
                pb = random.choice(B)
                cx = max(0, pa[0] + pb[0] + random.randint(-2, 2))
                cy = max(0, pa[1] + pb[1] + random.randint(-2, 2))
            else:
                cx = random.randint(0, 60)
                cy = random.randint(0, 60)
            print(cx, cy)

if __name__ == "__main__":
    main()
