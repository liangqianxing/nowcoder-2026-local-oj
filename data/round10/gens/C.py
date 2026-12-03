import random

def main():
    n = random.randint(1, 10)
    m = random.randint(1, 50)
    k = random.randint(1, 10)
    a = [random.randint(1, n) for _ in range(k)]
    print(n, m, k)
    print(*a)

if __name__ == "__main__":
    main()
