```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)  # equals n, but read anyway
    a = [next(it) for _ in range(n)]
    b = [next(it) for _ in range(m)]
    pos_in_b = [0]*(n+1)
    for idx, val in enumerate(b):
        pos_in_b[val] = idx
    mapped = [pos_in_b[val] for val in a]
    tails = []
    for x in mapped:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```