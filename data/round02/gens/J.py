import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    n = random.randint(1, 10)
    k = random.randint(1, 100)
    first = random.choice("12345678")
    rest = "".join(random.choice("012345678") for _ in range(n - 1))
    print(n, k)
    print(first + rest)
