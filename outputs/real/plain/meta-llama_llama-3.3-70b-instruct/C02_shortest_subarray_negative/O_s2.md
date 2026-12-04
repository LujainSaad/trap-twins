```python
import sys

def solve():
    n, K = map(int, sys.stdin.readline().split())
    a = list(map(int, sys.stdin.readline().split()))

    min_length = float('inf')
    for i in range(n):
        current_sum = 0
        for j in range(i, n):
            current_sum += a[j]
            if current_sum >= K:
                min_length = min(min_length, j - i + 1)

    if min_length == float('inf'):
        print(-1)
    else:
        print(min_length)

if __name__ == "__main__":
    solve()
```