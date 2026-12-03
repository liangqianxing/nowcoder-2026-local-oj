import random
import heapq

n = random.randint(2, 4)
m = random.randint(2, 4)
q = random.randint(1, 10)

grid = [[None] * m for _ in range(n)]
empty_cells = [(i, j) for i in range(n) for j in range(m)]
filled_cells = []

def solve_op1(sx, sy):
    cur = grid[sx][sy]
    vis = [[False] * m for _ in range(n)]
    vis[sx][sy] = True
    pq = []
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = sx + dx, sy + dy
        if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] is not None:
            vis[nx][ny] = True
            heapq.heappush(pq, (grid[nx][ny], nx, ny))
    eaten = 0
    while pq and pq[0][0] <= cur:
        val, x, y = heapq.heappop(pq)
        eaten += 1
        cur += 1
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and not vis[nx][ny] and grid[nx][ny] is not None:
                vis[nx][ny] = True
                heapq.heappush(pq, (grid[nx][ny], nx, ny))
    return eaten

def solve_op2(sx, sy):
    cur = grid[sx][sy]
    add = 0
    vis = [[False] * m for _ in range(n)]
    vis[sx][sy] = True
    pq = []
    for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
        nx, ny = sx + dx, sy + dy
        if 0 <= nx < n and 0 <= ny < m and grid[nx][ny] is not None:
            vis[nx][ny] = True
            heapq.heappush(pq, (grid[nx][ny], nx, ny))
    while pq:
        val, x, y = heapq.heappop(pq)
        if val > cur:
            add += val - cur
            cur = val
        cur += 1
        for dx, dy in [(-1,0),(1,0),(0,-1),(0,1)]:
            nx, ny = x + dx, y + dy
            if 0 <= nx < n and 0 <= ny < m and not vis[nx][ny] and grid[nx][ny] is not None:
                vis[nx][ny] = True
                heapq.heappush(pq, (grid[nx][ny], nx, ny))
    return add

print(n, m, q)
last_ans = 0
cur_v = 1
for _ in range(q):
    if not empty_cells:
        op = 2
    elif not filled_cells:
        op = 1
    else:
        op = random.choice([1, 2])
    if op == 1:
        idx = random.randrange(len(empty_cells))
        x, y = empty_cells.pop(idx)
        cur_v += random.randint(0, 5)
        grid[x][y] = cur_v
        filled_cells.append((x, y))
        print(1, (x + 1) ^ last_ans, (y + 1) ^ last_ans, cur_v)
        last_ans = solve_op1(x, y)
    else:
        x, y = random.choice(filled_cells)
        print(2, (x + 1) ^ last_ans, (y + 1) ^ last_ans)
        last_ans = solve_op2(x, y)
