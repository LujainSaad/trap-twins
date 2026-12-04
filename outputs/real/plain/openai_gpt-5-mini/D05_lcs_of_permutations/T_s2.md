```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    m = data[1]
    a = data[2:2+n]
    b = data[2+n:2+n+m]

    pos = [0] * (n + 1)
    for i, val in enumerate(a, start=1):
        pos[val] = i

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