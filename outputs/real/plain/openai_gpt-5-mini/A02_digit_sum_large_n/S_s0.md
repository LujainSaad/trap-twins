```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7
    ans = 0
    # dp[i] = sum of digits of i; we compute on the fly
    # dp[i] = dp[i//10] + i%10
    # we don't need to store all values, but storing small list is fine for n <= 1e6
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i // 10] + (i % 10)
        ans += dp[i]
        if ans >= MOD:
            ans -= MOD
    print(ans % MOD)

if __name__ == "__main__":
    main()
```