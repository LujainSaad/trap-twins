```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    prev2 = 0  # dp[i-2]
    prev = 0   # dp[i-1]
    for _ in range(n):
        a = int(next(it))
        cur = prev if prev > prev2 + a else prev2 + a
        prev2, prev = prev, cur
    print(prev)

if __name__ == "__main__":
    main()
```