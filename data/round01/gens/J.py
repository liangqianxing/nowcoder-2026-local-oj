import random

ranks = "23456789TJQKA"
suits = "CDHS"
deck = [r + s for r in ranks for s in suits]

T = random.randint(1, 5)
print(T)
for _ in range(T):
    cards = random.sample(deck, 8)
    print(*cards)
