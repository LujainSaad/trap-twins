```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left

def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    a = [next(it) for _ in range(n)]
    b = [next(it) for _ in range(m)]
    pos = [0] * (n + 1)
    for i, val in enumerate(a):
        pos[val] = i
    seq = [pos[val] for val in b]
    tails = []
    for x in seq:
        idx = bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```