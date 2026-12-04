```python
import sys

def solve():
    n = int(input())
    jobs = []
    for _ in range(n):
        si, ei = map(int, input().split())
        jobs.append((si, ei))

    jobs.sort(key=lambda x: x[1])

    count = 1
    end_time = jobs[0][1]
    for i in range(1, n):
        if jobs[i][0] >= end_time:
            count += 1
            end_time = jobs[i][1]

    print(count)

if __name__ == "__main__":
    solve()
```