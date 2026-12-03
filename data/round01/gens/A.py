import random

vowels = "aeiou"
consonants = "bcdfghjklmnpqrstvwxyz"
alphabet = vowels + consonants

n = random.randint(1, 10)
print(n)
for _ in range(n):
    mode = random.randint(0, 2)
    if mode == 0:
        # valid meme language
        s = "".join(
            random.choice(consonants) if i % 2 == 0 else random.choice(vowels)
            for i in range(8)
        )
    elif mode == 1:
        # length 8 random
        s = "".join(random.choice(alphabet) for _ in range(8))
    else:
        length = random.randint(1, 12)
        s = "".join(random.choice(alphabet) for _ in range(length))
    print(s)
