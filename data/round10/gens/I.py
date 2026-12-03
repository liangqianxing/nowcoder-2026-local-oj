import random

def rand_str():
    length = random.randint(1, 5)
    return ''.join(random.choice("abc") for _ in range(length))

def main():
    T = random.randint(1, 5)
    print(T)
    for _ in range(T):
        n = random.randint(1, 8)
        print(n)
        for _ in range(n):
            print(rand_str(), rand_str())

if __name__ == "__main__":
    main()
