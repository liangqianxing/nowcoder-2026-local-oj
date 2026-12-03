import random

def main():
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(3, 10)
        p = list(range(1, n + 1))
        random.shuffle(p)
        print(n)
        print(" ".join(map(str, p)))

if __name__ == "__main__":
    main()
