import random

def main():
    t = random.randint(1, 5)
    print(t)
    for _ in range(t):
        n = random.randint(2, 12)
        print(n)

if __name__ == "__main__":
    main()
