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
    intervals.sort()  # sort by end time
    ends = [e for e, s, v in intervals]
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        e, s, v = intervals[i - 1]
        p = bisect_right(ends, s)  # number of intervals with end <= s
        include = dp[p] + v
        dp[i] = dp[i - 1] if dp[i - 1] > include else include
    print(dp[n])

if __name__ == "__main__":
    main()
```