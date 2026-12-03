import random

def main():
    t = random.randint(1, 3)
    print(t)
    for _ in range(t):
        n = random.randint(1, 6)
        print(n)
        for _ in range(n):
            while True:
                a = random.randint(-10, 10)
                b = random.randint(-10, 10)
                if a != 0 or b != 0:
                    break
            c = random.randint(-10, 10)
            print(a, b, c)

if __name__ == "__main__":
    main()
