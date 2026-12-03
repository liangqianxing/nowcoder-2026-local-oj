import random

def main():
    n = random.randint(1, 10)
    k = random.randint(1, 10)
    a = [random.randint(0, 10) for _ in range(n)]
    print(n, k)
    print(" ".join(map(str, a)))

if __name__ == "__main__":
    main()
