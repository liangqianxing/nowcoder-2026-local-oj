import random

def main():
    n = random.randint(2, 10)
    p = list(range(1, n + 1))
    random.shuffle(p)
    print(n)
    print(*p)

if __name__ == "__main__":
    main()
