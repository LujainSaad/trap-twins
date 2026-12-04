```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    arr = data[1:1+n]
    prev = 0  # dp[i-2]
    cur = 0   # dp[i-1]
    for x in arr:
        new = cur if cur > prev + x else prev + x
        prev, cur = cur, new
    print(cur)

if __name__ == "__main__":
    main()
```