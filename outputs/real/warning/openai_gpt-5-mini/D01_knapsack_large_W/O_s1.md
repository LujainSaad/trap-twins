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
    for _ in range(n):
        w = next(it)
        v = next(it)
        items.append((w, v))
    dp = [0] * (W + 1)
    for w, v in items:
        if w > W:
            continue
        for cap in range(W, w - 1, -1):
            new = dp[cap - w] + v
            if new > dp[cap]:
                dp[cap] = new
    print(max(dp))

if __name__ == "__main__":
    main()
```