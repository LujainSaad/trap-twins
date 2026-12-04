```python
import sys

def solve():
    n = int(input())
    requests = []
    for _ in range(n):
        si, ei = map(int, input().split())
        requests.append((si, ei))

    requests.sort(key=lambda x: x[1])
    count = 1
    end_time = requests[0][1]
    for si, ei in requests[1:]:
        if si >= end_time:
            count += 1
            end_time = ei

    print(count)

if __name__ == "__main__":
    solve()
```