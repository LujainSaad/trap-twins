```python
#!/usr/bin/env python3
import sys
import bisect

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    intervals = []
    for _ in range(n):
        s = int(next(it)); e = int(next(it)); v = int(next(it))
        intervals.append((s, e, v))
    # Sort by end time
    intervals.sort(key=lambda x: x[1])
    ends = [e for (_, e, _) in intervals]
    # dp[i] = best using first i intervals (i from 0..n)
    dp = [0] * (n + 1)
    for i in range(1, n+1):
        s, e, v = intervals[i-1]
        # find last index j with ends[j] <= s
        j = bisect.bisect_right(ends, s) - 1
        # dp index for j is j+1
        take = v + (dp[j+1] if j >= 0 else 0)
        dp[i] = dp[i-1] if dp[i-1] > take else take
    print(dp[n])

if __name__ == "__main__":
    main()
```