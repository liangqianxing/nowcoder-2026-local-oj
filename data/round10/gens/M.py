import random

def gen_rbs(n):
    res = []
    open_left = n // 2
    close_left = n // 2
    bal = 0
    for _ in range(n):
        if open_left == 0:
            res.append(')')
            close_left -= 1
            bal -= 1
        elif bal == 0:
            res.append('(')
            open_left -= 1
            bal += 1
        else:
            if random.random() < 0.5:
                res.append('(')
                open_left -= 1
                bal += 1
            else:
                res.append(')')
                close_left -= 1
                bal -= 1
    return ''.join(res)

def main():
    T = random.randint(1, 5)
    print(T)
    for _ in range(T):
        n = 2 * random.randint(1, 5)
        s = gen_rbs(n)
        t = gen_rbs(n)
        a = [random.randint(1, 20) for _ in range(n)]
        b = [random.randint(1, 20) for _ in range(n)]
        print(n)
        print(s)
        print(t)
        print(*a)
        print(*b)

if __name__ == "__main__":
    main()
