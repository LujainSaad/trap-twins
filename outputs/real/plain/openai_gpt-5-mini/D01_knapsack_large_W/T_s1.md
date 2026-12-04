```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    W = int(next(it))
    items = []
    sumV = 0
    for _ in range(n):
        w = int(next(it)); v = int(next(it))
        items.append((w, v))
        sumV += v

    INF = 10**18
    dp = [INF] * (sumV + 1)
    dp[0] = 0

    for w, v in items:
        # iterate values in reverse to enforce 0/1 knapsack
        for val in range(sumV, v - 1, -1):
            prev = dp[val - v] + w
            if prev < dp[val]:
                dp[val] = prev

    # find maximum value achievable within weight W
    for val in range(sumV, -1, -1):
        if dp[val] <= W:
            print(val)
            return

if __name__ == "__main__":
    main()
```