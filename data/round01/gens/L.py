import random

n = random.randint(3, 12)
q = random.randint(1, 8)
alphabet = "abc"
S = "".join(random.choice(alphabet) for _ in range(n))
a = [random.randint(-20, 20) for _ in range(n)]
print(n, q)
print(S)
print(*a)
for _ in range(q):
    l = random.randint(0, n - 1)
    r = random.randint(l + 1, n)
    print(S[l:r])
