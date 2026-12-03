import random

def main():
    t = random.randint(1, 5)
    print(t)
    for _ in range(t):
        n = random.randint(1, 10)
        a = [random.randint(0, 8) for _ in range(n)]
        print(n)
        print(*a)

if __name__ == "__main__":
    main()
