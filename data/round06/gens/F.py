import random

def main():
    n = random.randint(2, 12)
    alphabet = "abcd"
    s = "".join(random.choice(alphabet) for _ in range(n))
    print(s)

if __name__ == "__main__":
    main()
