```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    W = int(next(it))
    weights = []
    values = []
    for _ in range(n):
        wi = int(next(it)); vi = int(next(it))
        weights.append(wi); values.append(vi)

    dp = [0] * (W + 1)
    for i in range(n):
        wi = weights[i]; vi = values[i]
        if wi > W:
            continue
        # iterate backwards to avoid reusing the same item
        for w in range(W, wi - 1, -1):
            newv = dp[w - wi] + vi
            if newv > dp[w]:
                dp[w] = newv

    # answer is max value achievable with total weight at most W
    print(max(dp))

if __name__ == "__main__":
    main()
```