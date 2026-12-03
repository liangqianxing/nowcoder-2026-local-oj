import random

def main():
    t = random.randint(1, 5)
    print(t)
    for _ in range(t):
        n = random.randint(0, 6)
        m = random.randint(0, 6)
        a = random.randint(0, n)
        b = random.randint(0, m)
        print(n, m, a, b)

if __name__ == "__main__":
    main()
