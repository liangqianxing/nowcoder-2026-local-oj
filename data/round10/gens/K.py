import random

def main():
    n = random.randint(1, 3)
    m = 3 * n
    mat = [[0] * m for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            v = random.randint(-20, 20)
            mat[i][j] = v
            mat[j][i] = v
    print(n)
    for row in mat:
        print(*row)

if __name__ == "__main__":
    main()
