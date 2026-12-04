```python
import sys
import heapq

def read_ints():
    return map(int, sys.stdin.readline().split())

def read_int():
    return int(sys.stdin.readline())

def solve():
    h, w = read_ints()
    g = [list(read_ints()) for _ in range(h)]

    dp = [[float('inf')] * w for _ in range(h)]
    dp[0][0] = g[0][0]

    queue = [(g[0][0], 0, 0)]
    while queue:
        cost, r, c = heapq.heappop(queue)

        for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nr, nc = r + dr, c + dc

            if 0 <= nr < h and 0 <= nc < w:
                new_cost = cost + g[nr][nc]
                if new_cost < dp[nr][nc]:
                    dp[nr][nc] = new_cost
                    heapq.heappush(queue, (new_cost, nr, nc))

    print(dp[-1][-1])

if __name__ == '__main__':
    solve()
```