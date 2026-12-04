```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    m = next(it)
    a = [next(it) for _ in range(n)]
    b = [next(it) for _ in range(m)]
    dp = [0] * (m + 1)
    for i in range(n):
        prev = 0
        ai = a[i]
        for j in range(1, m + 1):
            tmp = dp[j]
            if ai == b[j-1]:
                dp[j] = prev + 1
            else:
                if dp[j-1] > dp[j]:
                    dp[j] = dp[j-1]
            prev = tmp
    print(dp[m])

if __name__ == "__main__":
    main()
```