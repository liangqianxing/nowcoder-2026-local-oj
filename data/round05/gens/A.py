import random

def main():
    n = random.randint(1, 10)
    q = random.randint(1, 10)
    alphabet = "abc"
    s = "".join(random.choice(alphabet) for _ in range(n))
    a = [random.randint(0, 10) for _ in range(n)]
    print(n, q)
    print(s)
    print(" ".join(map(str, a)))
    for _ in range(q):
        op = random.randint(1, 3)
        if op == 1:
            i = random.randint(1, n)
            x = random.randint(0, 10)
            print(1, i, x)
        elif op == 2:
            p = random.randint(1, n)
            m = random.randint(1, n - p + 1)
            print(2, p, m)
        else:
            p = random.randint(1, n)
            m = random.randint(1, n - p + 1)
            k = random.randint(1, 50)
            print(3, p, m, k)

if __name__ == "__main__":
    main()
