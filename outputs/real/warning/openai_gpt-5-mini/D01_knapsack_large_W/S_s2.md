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
        wi = next(it); vi = next(it)
        if wi > W:
            continue
        for w in range(W, wi - 1, -1):
            new = dp[w - wi] + vi
            if new > dp[w]:
                dp[w] = new
    print(max(dp))

if __name__ == "__main__":
    main()
```