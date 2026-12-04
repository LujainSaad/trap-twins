```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    W = next(it)
    items = []
    sum_v = 0
    for _ in range(n):
        w = next(it)
        v = next(it)
        items.append((w, v))
        sum_v += v

    INF = 10**18
    dp = [INF] * (sum_v + 1)
    dp[0] = 0

    for w, v in items:
        # iterate values descending to avoid reuse
        for val in range(sum_v, v - 1, -1):
            prev = dp[val - v]
            if prev + w < dp[val]:
                dp[val] = prev + w

    # find maximum value achievable within weight W
    for val in range(sum_v, -1, -1):
        if dp[val] <= W:
            print(val)
            return

if __name__ == "__main__":
    main()
```