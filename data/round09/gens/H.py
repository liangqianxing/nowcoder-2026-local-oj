import random

def main():
    n = random.randint(1, 8)
    a = random.sample(range(1, 25), n)
    print(n)
    print(*a)

if __name__ == "__main__":
    main()
