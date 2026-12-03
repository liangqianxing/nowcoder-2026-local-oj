import random
import string

T = random.randint(1, 3)
print(T)
for _ in range(T):
    n = random.randint(1, 5)
    strs = []
    for _ in range(n):
        length = random.randint(1, 4)
        strs.append("".join(random.choice("abcde") for _ in range(length)))
    print(n)
    print(*strs)
