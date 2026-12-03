import random

def main():
    t = random.randint(1, 5)
    print(t)
    for _ in range(t):
        n = random.randint(0, 100)
        d = random.randint(0, 100)
        print(n, d)

if __name__ == "__main__":
    main()
