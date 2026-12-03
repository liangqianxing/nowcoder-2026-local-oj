import random

def main():
    n = random.randint(2, 8)
    q = random.randint(1, 10)
    a = [random.randint(1, 20) for _ in range(n)]
    b = [random.randint(1, 20) for _ in range(n)]
    print(n, q)
    print(" ".join(map(str, a)))
    print(" ".join(map(str, b)))
    for _ in range(q):
        op = random.randint(1, 3)
        if op in (1, 2):
            i = random.randint(1, n)
            x = random.randint(1, 20)
            print(op, i, x)
        else:
            l = random.randint(1, n - 1)
            r = random.randint(l + 1, n)
            print(3, l, r)

if __name__ == "__main__":
    main()
