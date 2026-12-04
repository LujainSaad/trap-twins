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
    dp = [0] * (m + 1)
    for ai in a:
        prev = 0
        # iterate j from 1..m, b index is j-1
        for j in range(1, m + 1):
            temp = dp[j]
            if ai == b[j-1]:
                dp[j] = prev + 1
            else:
                # max of dp[j] (old, corresponds to skipping ai) and dp[j-1] (skipping b[j-1])
                if dp[j-1] > dp[j]:
                    dp[j] = dp[j-1]
            prev = temp
    print(dp[m])

if __name__ == "__main__":
    main()
```