import math
import random

def main():
    T = random.randint(1, 5)
    print(T)
    for _ in range(T):
        sx = random.randint(-20, 20)
        sy = random.randint(1, 20)
        x = random.randint(0, 15)
        y = random.randint(1, 15)
        r2 = x * x + y * y
        pts = []
        lim = int(math.isqrt(r2))
        for px in range(-lim, lim + 1):
            rem = r2 - px * px
            py = int(math.isqrt(rem))
            if py >= 1 and py * py == rem:
                pts.append((px, py))
        p1 = random.choice(pts)
        p2 = random.choice(pts)
        if math.atan2(p1[1], p1[0]) > math.atan2(p2[1], p2[0]):
            p1, p2 = p2, p1
        print(sx, sy, p1[0], p1[1], p2[0], p2[1])

if __name__ == "__main__":
    main()
