```python
#!/usr/bin/env python3
import sys
from bisect import bisect_right

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(data)
    try:
        n = int(next(it))
    except StopIteration:
        return
    intervals = []
    for _ in range(n):
        s = int(next(it)); e = int(next(it)); v = int(next(it))
        intervals.append((e, s, v))
    intervals.sort()  # sort by end time
    ends = [e for e, s, v in intervals]
    dp = [0] * (n + 1)
    for i, (e, s, v) in enumerate(intervals, start=1):
        k = bisect_right(ends, s)  # number of intervals with end <= s
        # dp[k] is best using first k intervals (non-conflicting with current)
        dp[i] = dp[i-1] if dp[i-1] > dp[k] + v else dp[k] + v
    print(dp[n])

if __name__ == "__main__":
    main()
```