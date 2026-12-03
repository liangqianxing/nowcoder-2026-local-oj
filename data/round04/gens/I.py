import random
import string

T = random.randint(1, 3)
print(T)
letters = string.ascii_letters
for _ in range(T):
    parts = []
    for _ in range(random.randint(1, 3)):
        if random.random() < 0.6:
            parts.append("Rounddo" + "g" * random.randint(1, 5))
        else:
            parts.append("".join(random.choice(letters) for _ in range(random.randint(1, 6))))
    s = "".join(parts)
    if len(s) > 1:
        shift = random.randint(0, len(s) - 1)
        s = s[shift:] + s[:shift]
    k = random.randint(1, 5)
    print(s)
    print(k)
