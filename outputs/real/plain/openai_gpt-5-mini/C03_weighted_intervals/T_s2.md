```python
#!/usr/bin/env python3
import sys
from bisect import bisect_right

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    intervals = []
    for _ in range(n):
        s = next(it); e = next(it); v = next(it)
        intervals.append((e, s, v))
    intervals.sort()  # sort by end time (e, s, v)
    ends = [iv[0] for iv in intervals]
    starts = [iv[1] for iv in intervals]
    vals = [iv[2] for iv in intervals]
    dp = [0] * (n + 1)
    for i in range(1, n+1):
        s = starts[i-1]
        v = vals[i-1]
        # number of intervals with end <= s
        p = bisect_right(ends, s)
        include = v + dp[p]
        exclude = dp[i-1]
        dp[i] = include if include > exclude else exclude
    print(dp[n])

if __name__ == "__main__":
    main()
```