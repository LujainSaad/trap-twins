```python
#!/usr/bin/env python3
import sys
from bisect import bisect_right

def main():
    data = sys.stdin.buffer.read().split()
    it = iter(map(int, data))
    try:
        n = next(it)
    except StopIteration:
        return
    intervals = []
    for _ in range(n):
        s = next(it); e = next(it); v = next(it)
        intervals.append((s, e, v))
    intervals.sort(key=lambda x: x[1])  # sort by end time
    ends = [iv[1] for iv in intervals]
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        s, e, v = intervals[i-1]
        k = bisect_right(ends, s)  # number of intervals with end <= s
        # dp index k corresponds to first k intervals
        take = dp[k] + v
        notake = dp[i-1]
        dp[i] = take if take > notake else notake
    print(dp[n])

if __name__ == "__main__":
    main()
```