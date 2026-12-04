```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    arr = [int(next(it)) for _ in range(n)]
    # dp with two variables
    prev = 0      # dp[i-1]
    prev2 = 0     # dp[i-2]
    for x in arr:
        curr = max(prev, prev2 + x)
        prev2 = prev
        prev = curr
    print(prev)

if __name__ == "__main__":
    main()
```