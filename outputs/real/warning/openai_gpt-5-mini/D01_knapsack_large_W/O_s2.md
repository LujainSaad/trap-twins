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
        w = next(it); v = next(it)
        items.append((w, v))
    dp = [0] * (W + 1)
    for w, v in items:
        if w > W:
            continue
        # iterate backwards to ensure 0/1 property
        for cur in range(W, w - 1, -1):
            nv = dp[cur - w] + v
            if nv > dp[cur]:
                dp[cur] = nv
    print(max(dp))

if __name__ == "__main__":
    main()
```