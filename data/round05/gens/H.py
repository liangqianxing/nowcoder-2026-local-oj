import random

def main():
    N = random.randint(2, 8)
    M = random.randint(1, 10)
    B = [random.randint(0, M) for _ in range(N - 1)]
    print(N, M)
    print(" ".join(map(str, B)))

if __name__ == "__main__":
    main()
