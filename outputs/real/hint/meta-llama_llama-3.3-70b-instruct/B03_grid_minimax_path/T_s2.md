```python
import sys
from collections import deque

def main():
    input = sys.stdin.readline
    h, w = map(int, input().split())
    g = [list(map(int, input().split())) for _ in range(h)]

    def check(mid):
        visited = [[False]*w for _ in range(h)]
        queue = deque([(0, 0)])
        visited[0][0] = True
        while queue:
            x, y = queue.popleft()
            if x == h - 1 and y == w - 1:
                return True
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                nx, ny = x + dx, y + dy
                if 0 <= nx < h and 0 <= ny < w and not visited[nx][ny] and g[nx][ny] <= mid:
                    queue.append((nx, ny))
                    visited[nx][ny] = True
        return False

    left, right = 0, 10**9
    while left < right:
        mid = (left + right) // 2
        if check(mid):
            right = mid
        else:
            left = mid + 1
    print(left)

if __name__ == "__main__":
    main()
```