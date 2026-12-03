import random

n = random.randint(1, 8)
m = random.randint(1, 20)
alphabet = "abc"
print(n, m)
for _ in range(n):
    s_len = random.randint(1, 8)
    print(''.join(random.choice(alphabet) for _ in range(s_len)))
