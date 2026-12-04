```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    S = next(it)
    a = [next(it) for _ in range(n)]
    dp = [0] * (S + 1)
    dp[0] = 1
    for val in a:
        if val > S:
            continue
        for s in range(S, val - 1, -1):
            dp[s] = (dp[s] + dp[s - val]) % MOD
    print(dp[S] % MOD)

if __name__ == "__main__":
    main()
```