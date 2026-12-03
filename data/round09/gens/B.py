import random

def main():
    n = random.randint(1, 8)
    m = random.randint(1, min(n * n, 20))
    cells = [(i, j) for i in range(1, n + 1) for j in range(1, n + 1)]
    chosen = random.sample(cells, m)
    print(n, m)
    for x, y in chosen:
        print(x, y)

if __name__ == "__main__":
    main()
