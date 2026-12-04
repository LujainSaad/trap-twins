```python
#!/usr/bin/env python3
import sys
from bisect import bisect_right

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    intervals = []
    for _ in range(n):
        s = int(next(it)); e = int(next(it)); v = int(next(it))
        intervals.append((e, s, v))
    intervals.sort()  # sort by end time (e, s, v)

    ends = [iv[0] for iv in intervals]
    dp = [0] * (n + 1)  # dp[0]=0, dp[i] for first i intervals

    for i in range(n):
        e, s, v = intervals[i]
        # find last index j with ends[j] <= s
        j = bisect_right(ends, s) - 1
        if j >= 0:
            candidate = dp[j+1] + v
        else:
            candidate = v
        # either skip this interval or take it
        dp[i+1] = dp[i] if dp[i] > candidate else candidate

    print(dp[n])

if __name__ == "__main__":
    main()
```