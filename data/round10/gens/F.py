import random

def main():
    n = random.randint(1, 10)
    s = ''.join(random.choice("abcd") for _ in range(n))
    q = random.randint(1, 10)
    print(n)
    print(s)
    print(q)
    for _ in range(q):
        l = random.randint(1, n)
        r = random.randint(l, n)
        print(l, r)

if __name__ == "__main__":
    main()
