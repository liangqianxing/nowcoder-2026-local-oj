import random

def main():
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(1, 8)
        k = random.randint(0, n)
        m = random.randint(0, 2 * n)
        a = [random.randint(0, m) for _ in range(n)]
        print(n, k, m)
        print(" ".join(map(str, a)))

if __name__ == "__main__":
    main()
