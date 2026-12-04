```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    W = next(it)
    items = []
    total_value = 0
    for _ in range(n):
        w = next(it); v = next(it)
        items.append((w, v))
        total_value += v

    INF = 10**18
    dp = [INF] * (total_value + 1)
    dp[0] = 0

    for w, v in items:
        # iterate values descending to avoid reuse
        for val in range(total_value, v - 1, -1):
            prev = dp[val - v] + w
            if prev < dp[val]:
                dp[val] = prev

    # find maximum value achievable within weight W
    for val in range(total_value, -1, -1):
        if dp[val] <= W:
            print(val)
            return

if __name__ == "__main__":
    main()
```