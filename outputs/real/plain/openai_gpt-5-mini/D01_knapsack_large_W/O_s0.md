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
        wi = next(it)
        vi = next(it)
        if wi > W:
            continue
        for w in range(W, wi - 1, -1):
            val = dp[w - wi] + vi
            if val > dp[w]:
                dp[w] = val
    print(dp[W])

if __name__ == "__main__":
    main()
```