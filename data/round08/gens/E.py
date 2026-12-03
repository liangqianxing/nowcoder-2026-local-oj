import random

alphabet = "abcd"
s_len = random.randint(1, 12)
p_len = random.randint(1, 12)
s = ''.join(random.choice(alphabet) for _ in range(s_len))
p = ''.join(random.choice(alphabet) for _ in range(p_len))
print(s)
print(p)
