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
    sumv = 0
    for _ in range(n):
        w = int(next(it)); v = int(next(it))
        items.append((w, v))
        sumv += v
    INF = 10**30
    dp = [INF] * (sumv + 1)
    dp[0] = 0
    for w, v in items:
        for val in range(sumv, v-1, -1):
            prev = dp[val - v] + w
            if prev < dp[val]:
                dp[val] = prev
    ans = 0
    for val in range(sumv + 1):
        if dp[val] <= W and val > ans:
            ans = val
    print(ans)

if __name__ == "__main__":
    main()
```