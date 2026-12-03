import random

T = random.randint(1, 5)
print(T)
for _ in range(T):
    k = random.randint(3, 25)
    # Simulate a valid game from (1, 1) to get valid (x1, y1) and (x2, y2)
    x, y = 1, 1
    states = [(x, y)]
    while not (max(x, y) >= k and abs(x - y) >= 2):
        if random.randint(0, 1) == 0:
            x += 1
        else:
            y += 1
        states.append((x, y))
        if len(states) > 100:
            break
    # Pick i < j such that x1 < x2 and states[i] is not ended
    valid_pairs = []
    for i in range(len(states) - 1):
        x1, y1 = states[i]
        if max(x1, y1) >= k and abs(x1 - y1) >= 2:
            continue
        for j in range(i + 1, len(states)):
            x2, y2 = states[j]
            if x1 < x2 and y1 <= y2 and (max(x2, y2) <= k or abs(x2 - y2) <= 2):
                valid_pairs.append((x1, y1, x2, y2))
    if valid_pairs:
        x1, y1, x2, y2 = random.choice(valid_pairs)
    else:
        x1, y1, x2, y2 = 1, 1, 2, 1
    print(k, x1, y1, x2, y2)
