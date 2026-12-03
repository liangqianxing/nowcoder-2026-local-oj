import random

def main():
    T = random.randint(1, 3)
    print(T)
    for _ in range(T):
        n = random.randint(1, 5)
        m = random.randint(1, 5)
        print(n, m)
        for _ in range(n):
            row = [random.randint(-10, 10) for _ in range(m)]
            print(" ".join(map(str, row)))

if __name__ == "__main__":
    main()
