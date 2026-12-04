```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    m = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    b = [int(next(it)) for _ in range(m)]
    pos = [0]*(n+1)
    for i, val in enumerate(a):
        pos[val] = i  # 0-based positions
    seq = [pos[val] for val in b]
    tails = []
    for x in seq:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```