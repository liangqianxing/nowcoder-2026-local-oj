import random

primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
t = random.randint(1, 5)
print(t)
for _ in range(t):
    P = random.choice(primes)
    n = random.randint(2, P - 1)
    print(n, P)
