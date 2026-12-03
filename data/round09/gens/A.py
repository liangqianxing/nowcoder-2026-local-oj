import random

def main():
    t = random.randint(1, 5)
    print(t)
    for _ in range(t):
        if random.random() < 0.3:
            k = random.randint(1, 20)
        else:
            k = random.randint(1, 1000)
        print(k)

if __name__ == "__main__":
    main()
