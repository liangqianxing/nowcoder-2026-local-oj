import random

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(3, 10)
    pts = [(random.randint(-10, 10), random.randint(-10, 10))]
    while len(pts) < n:
        nx, ny = random.randint(-10, 10), random.randint(-10, 10)
        if (nx, ny) == pts[-1]:
            continue
        if len(pts) >= 2:
            dx1 = pts[-1][0] - pts[-2][0]
            dy1 = pts[-1][1] - pts[-2][1]
            dx2 = nx - pts[-1][0]
            dy2 = ny - pts[-1][1]
            if dx1 * dy2 - dy1 * dx2 == 0 and dx1 * dx2 + dy1 * dy2 < 0:
                continue
        pts.append((nx, ny))
    print(n)
    for x, y in pts:
        print(x, y)
