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
    Vsum = 0
    for _ in range(n):
        w = next(it); v = next(it)
        items.append((w,v))
        Vsum += v

    INF = 10**30
    dp = [INF] * (Vsum + 1)
    dp[0] = 0

    for w, v in items:
        # iterate backwards over value
        for val in range(Vsum, v-1, -1):
            prev = dp[val - v]
            if prev + w < dp[val]:
                dp[val] = prev + w

    ans = 0
    for val in range(Vsum + 1):
        if dp[val] <= W and val > ans:
            ans = val
    print(ans)

if __name__ == "__main__":
    main()
```