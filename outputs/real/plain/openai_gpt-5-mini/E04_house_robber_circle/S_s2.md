```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    b = [int(next(it)) for _ in range(n)]
    prev = 0        # dp[i-1]
    prev_prev = 0   # dp[i-2]
    for x in b:
        cur = max(prev, prev_prev + x)
        prev_prev = prev
        prev = cur
    print(prev)

if __name__ == "__main__":
    main()
```