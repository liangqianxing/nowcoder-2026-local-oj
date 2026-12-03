import random

def main():
    T = random.randint(1, 3)
    print(T)
    for _ in range(T):
        H = random.randint(1, 5)
        N = random.randint(0, 10)
        K = random.randint(1, N + 1)
        print(H, N, K)

if __name__ == "__main__":
    main()
