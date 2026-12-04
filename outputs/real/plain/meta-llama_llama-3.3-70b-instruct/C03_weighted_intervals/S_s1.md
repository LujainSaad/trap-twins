```python
import sys

def solve():
    n = int(input())
    jobs = []
    for _ in range(n):
        s, e = map(int, input().split())
        jobs.append((s, e))

    jobs.sort(key=lambda x: x[1])
    end_time = -1
    count = 0
    for s, e in jobs:
        if s >= end_time:
            count += 1
            end_time = e

    print(count)

if __name__ == "__main__":
    solve()
```