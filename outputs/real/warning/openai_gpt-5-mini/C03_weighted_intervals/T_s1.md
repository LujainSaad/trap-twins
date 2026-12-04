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
        intervals.append((s,e,v))
    # sort by end time
    intervals.sort(key=lambda x: x[1])
    ends = [e for (_,e,_) in intervals]
    dp = [0] * (n+1)
    for i in range(1, n+1):
        s, e, v = intervals[i-1]
        # p = number of intervals with end <= s
        p = bisect_right(ends, s)
        take = dp[p] + v
        skip = dp[i-1]
        dp[i] = take if take > skip else skip
    print(dp[n])

if __name__ == "__main__":
    main()
```