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
    items = [(next(it), next(it)) for _ in range(n)]  # (wi, vi)

    NEG = -10**30
    dp = [NEG] * (W + 1)
    dp[0] = 0

    for wi, vi in items:
        # iterate backwards to ensure 0/1 knapsack
        for w in range(W, wi - 1, -1):
            prev = dp[w - wi]
            if prev != NEG:
                val = prev + vi
                if val > dp[w]:
                    dp[w] = val

    print(max(dp))

if __name__ == "__main__":
    main()
```