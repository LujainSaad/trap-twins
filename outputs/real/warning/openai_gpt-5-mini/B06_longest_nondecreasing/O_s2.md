```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    tails = []  # tails[len-1] = minimal tail value of an increasing subsequence of length len
    for x in arr:
        i = bisect_left(tails, x)  # place x at first position >= x (strictly increasing)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```