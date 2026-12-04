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
    w = []
    v = []
    for _ in range(n):
        wi = next(it)
        vi = next(it)
        w.append(wi)
        v.append(vi)
    Vsum = sum(v)
    INF = 10**30
    dp = [INF] * (Vsum + 1)
    dp[0] = 0
    for i in range(n):
        wi = w[i]
        vi = v[i]
        # iterate values descending to avoid reuse
        for val in range(Vsum, vi - 1, -1):
            prev = dp[val - vi] + wi
            if prev < dp[val]:
                dp[val] = prev
    ans = 0
    for val in range(Vsum + 1):
        if dp[val] <= W and val > ans:
            ans = val
    print(ans)

if __name__ == "__main__":
    main()
```