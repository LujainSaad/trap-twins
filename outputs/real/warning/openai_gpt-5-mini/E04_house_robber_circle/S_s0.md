```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    b = data[1:1+n]
    prev2 = 0  # dp[i-2]
    prev = 0   # dp[i-1]
    for val in b:
        cur = prev if prev > prev2 + val else prev2 + val
        prev2, prev = prev, cur
    print(prev)

if __name__ == "__main__":
    main()
```