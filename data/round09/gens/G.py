import random

def main():
    n = random.randint(3, 10)
    a = [random.randint(0, 10) for _ in range(n)]
    print(n)
    print(*a)

if __name__ == "__main__":
    main()
