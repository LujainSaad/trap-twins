```python
#!/usr/bin/env python3
import sys
import bisect

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    tails = []
    for x in arr:
        # For non-decreasing subsequence use bisect_right (first element > x)
        i = bisect.bisect_right(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    print(len(tails))

if __name__ == "__main__":
    main()
```