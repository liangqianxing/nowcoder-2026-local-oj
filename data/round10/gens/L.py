import random

def main():
    T = random.randint(1, 5)
    print(T)
    for _ in range(T):
        m = random.randint(1, 20)
        r = random.randint(1, 20)
        c = random.randint(1, 20)
        print(m, r, c)

if __name__ == "__main__":
    main()
