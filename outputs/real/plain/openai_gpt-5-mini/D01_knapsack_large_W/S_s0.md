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
    dp = [0] * (W + 1)
    for _ in range(n):
        w = next(it); v = next(it)
        # iterate backwards to ensure 0/1 knapsack
        for j in range(W, w - 1, -1):
            val = dp[j - w] + v
            if val > dp[j]:
                dp[j] = val
    print(max(dp))

if __name__ == "__main__":
    main()
```