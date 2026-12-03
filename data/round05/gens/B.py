import random

def has_positive_area(pts):
    p0 = pts[0]
    for i in range(1, len(pts)):
        for j in range(i + 1, len(pts)):
            x1, y1 = pts[i][0] - p0[0], pts[i][1] - p0[1]
            x2, y2 = pts[j][0] - p0[0], pts[j][1] - p0[1]
            if x1 * y2 - x2 * y1 != 0:
                return True
    return False

def gen_points(cnt):
    while True:
        pts = [(random.randint(-5, 5), random.randint(-5, 5)) for _ in range(cnt)]
        if has_positive_area(pts):
            return pts

def main():
    n = random.randint(3, 8)
    m = random.randint(3, 8)
    q = random.randint(1, 5)
    A = gen_points(n)
    B = gen_points(m)
    print(n, m, q)
    for x, y in A:
        print(x, y)
    for x, y in B:
        print(x, y)
    for _ in range(q):
        print(random.randint(1, 20))

if __name__ == "__main__":
    main()
