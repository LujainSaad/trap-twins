```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    tails = []
    for x in arr:
        pos = bisect_left(tails, x)  # for strictly increasing subsequence
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```