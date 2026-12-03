import random
import string

n = random.randint(1, 8)
names = set()
while len(names) < n:
    w_cnt = random.randint(1, 4)
    words = []
    for _ in range(w_cnt):
        w_len = random.randint(1, 6)
        first = random.choice(string.ascii_uppercase)
        rest = ''.join(random.choice(string.ascii_lowercase) for _ in range(w_len - 1))
        words.append(first + rest)
    names.add(' '.join(words))
print(n)
for name in names:
    print(name)
