```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    # dp[i] = sum of digits of i
    # dp[i] = dp[i//10] + (i % 10)
    total = 0
    dp = [0] * (n + 1)
    for i in range(1, n + 1):
        dp[i] = dp[i // 10] + (i % 10)
        total += dp[i]
    print(total % MOD)

if __name__ == "__main__":
    main()
```