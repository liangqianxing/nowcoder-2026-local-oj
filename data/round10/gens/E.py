import random

def main():
    T = random.randint(1, 5)
    print(T)
    for _ in range(T):
        a = [random.randint(0, 10) for _ in range(5)]
        print(*a)

if __name__ == "__main__":
    main()
