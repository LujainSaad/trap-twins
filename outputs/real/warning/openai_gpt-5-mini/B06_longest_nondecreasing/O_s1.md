```python
#!/usr/bin/env python3
import sys
from bisect import bisect_left

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    tails = []
    for x in a:
        i = bisect_left(tails, x)  # position for strictly increasing subsequence
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```