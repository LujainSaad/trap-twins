```python
import sys

def solve():
    n = int(input())
    jobs = []
    for _ in range(n):
        si, ei = map(int, input().split())
        jobs.append((si, ei))

    jobs.sort(key=lambda x: x[1])
    end_time = -1
    count = 0
    for si, ei in jobs:
        if si >= end_time:
            count += 1
            end_time = ei

    print(count)

if __name__ == "__main__":
    solve()
```