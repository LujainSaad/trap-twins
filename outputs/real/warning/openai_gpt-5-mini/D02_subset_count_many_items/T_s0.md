```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    S = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    MOD = 10**9 + 7

    dp = [0] * (S + 1)
    dp[0] = 1
    for val in a:
        if val > S:
            continue
        # iterate backwards to avoid reusing the same item
        for s in range(S, val - 1, -1):
            dp[s] = (dp[s] + dp[s - val]) % MOD

    print(dp[S] % MOD)

if __name__ == "__main__":
    main()
```