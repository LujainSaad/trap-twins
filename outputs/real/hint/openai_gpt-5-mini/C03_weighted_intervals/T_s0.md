```python
#!/usr/bin/env python3
import sys
import bisect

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
    dp = [0] * (n + 1)
    for i in range(1, n+1):
        e, s, v = intervals[i-1]
        # find count of intervals with end <= s
        p = bisect.bisect_right(ends, s)
        take = dp[p] + v
        dp[i] = dp[i-1] if dp[i-1] > take else take
    print(dp[n])

if __name__ == "__main__":
    main()
```