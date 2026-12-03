import random

def main():
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(2, 8)
        m = random.randint(0, 12)
        k = random.randint(1, 10)
        print(n, m, k)
        for _ in range(m):
            u = random.randint(1, n)
            v = random.randint(1, n)
            print(u, v)

if __name__ == "__main__":
    main()
