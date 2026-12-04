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
    sum_v = 0
    for _ in range(n):
        w = next(it); v = next(it)
        items.append((w,v))
        sum_v += v

    INF = 10**18
    dp = [INF] * (sum_v + 1)
    dp[0] = 0

    for w,v in items:
        # iterate values downward
        for val in range(sum_v, v-1, -1):
            prev = dp[val-v] + w
            if prev < dp[val]:
                dp[val] = prev

    ans = 0
    for val in range(sum_v + 1):
        if dp[val] <= W and val > ans:
            ans = val
    print(ans)

if __name__ == "__main__":
    main()
```