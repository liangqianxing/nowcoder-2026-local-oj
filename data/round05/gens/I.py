import random

def main():
    T = random.randint(1, 3)
    print(T)
    for _ in range(T):
        n = random.randint(1, 4)
        N = (1 << n) - 1
        s = "".join(random.choice("01") for _ in range(N))
        print(n)
        print(s)

if __name__ == "__main__":
    main()
