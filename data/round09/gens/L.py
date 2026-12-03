import random

def main():
    t = random.randint(1, 5)
    print(t)
    for _ in range(t):
        n = random.randint(1, 6)
        a = [random.randint(1, 20) for _ in range(2 * n)]
        print(n)
        print(*a)

if __name__ == "__main__":
    main()
