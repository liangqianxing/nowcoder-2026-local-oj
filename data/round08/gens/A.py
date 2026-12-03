import random

t = random.randint(1, 5)
print(t)
chars = "#OQ.?"
for _ in range(t):
    n = random.randint(1, 6)
    m = random.randint(1, 6)
    print(n, m)
    for _ in range(n):
        print(''.join(random.choice(chars) for _ in range(m)))
