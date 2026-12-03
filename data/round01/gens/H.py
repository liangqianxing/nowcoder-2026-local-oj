import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    k = random.choice([random.randint(1, 20), random.randint(1, 10**9)])
    a = "".join(random.choice("RSP") for _ in range(3))
    b = "".join(random.choice("RSP") for _ in range(3))
    print(k)
    print(a)
    print(b)
