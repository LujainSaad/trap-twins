```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it); m = next(it)
    a = [next(it) for _ in range(n)]
    b = [next(it) for _ in range(m)]

    # Ensure m is the smaller dimension for a slightly faster inner loop (optional)
    # We will not swap sequences because the dp uses b indexed; but it's fine as is.
    dp = [0] * (m + 1)
    for ai in a:
        prev = 0
        # localize for speed
        dp_j_minus_1 = dp  # alias
        for j in range(1, m + 1):
            temp = dp[j]
            if ai == b[j-1]:
                dp[j] = prev + 1
            else:
                if dp[j-1] > dp[j]:
                    dp[j] = dp[j-1]
            prev = temp
    print(dp[m])

if __name__ == "__main__":
    main()
```