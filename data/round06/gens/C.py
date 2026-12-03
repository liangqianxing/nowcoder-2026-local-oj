import random

def main():
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(2, 8)
        print(n)
        perm = list(range(1, n + 1))
        random.shuffle(perm)
        for i in range(1, n):
            p = random.randint(0, i - 1)
            u, v = perm[p], perm[i]
            if random.random() < 0.5:
                u, v = v, u
            print(u, v)

if __name__ == "__main__":
    main()
