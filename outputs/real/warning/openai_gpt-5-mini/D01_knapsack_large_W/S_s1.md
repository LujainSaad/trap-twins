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
    for _ in range(n):
        wi = next(it)
        vi = next(it)
        items.append((wi, vi))
    dp = [0] * (W + 1)
    for wi, vi in items:
        if wi > W:
            continue
        for cap in range(W, wi - 1, -1):
            val = dp[cap - wi] + vi
            if val > dp[cap]:
                dp[cap] = val
    print(dp[W])

if __name__ == "__main__":
    main()
```