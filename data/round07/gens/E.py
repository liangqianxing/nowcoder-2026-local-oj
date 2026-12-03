import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    k = random.randint(1, 4)
    t = random.choice(["00", "01", "10", "11"])
    total = 3 ** k
    cuts = sorted(random.randint(0, total) for _ in range(3))
    c = [cuts[0], cuts[1] - cuts[0], cuts[2] - cuts[1], total - cuts[2]]
    print(k, t)
    print(*c)
