```python
#!/usr/bin/env python3
import sys
import bisect

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    tails = []
    for x in arr:
        # position of first element >= x (for strictly increasing subsequence)
        i = bisect.bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```