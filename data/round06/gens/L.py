import random

def main():
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(1, 10)
        q = random.randint(1, 10)
        alphabet = "abcd"
        s = "".join(random.choice(alphabet) for _ in range(n))
        print(n, q)
        print(s)
        for _ in range(q):
            l = random.randint(1, n)
            r = random.randint(l, n)
            print(l, r)

if __name__ == "__main__":
    main()
