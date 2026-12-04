```python
#!/usr/bin/env python3
import sys
from bisect import bisect_right

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    tails = []  # tails[i] = minimum possible tail value of a non-decreasing subsequence of length i+1
    for x in arr:
        pos = bisect_right(tails, x)  # allow equal elements (non-decreasing)
        if pos == len(tails):
            tails.append(x)
        else:
            tails[pos] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```