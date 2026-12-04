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
    tails = []
    for x in arr:
        i = bisect_right(tails, x)  # place to allow non-decreasing sequence (<= allowed)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```