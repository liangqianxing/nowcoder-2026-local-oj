import random

def main():
    n = random.randint(1, 6)
    a = [random.randint(1, 5) for _ in range(n)]
    b = [random.randint(0, 998244354) for _ in range(n)]
    print(n)
    print(*a)
    print(*b)
    for ai in a:
        f = [random.randint(0, u - 1) for u in range(1, ai + 1)]
        print(*f)

if __name__ == "__main__":
    main()
