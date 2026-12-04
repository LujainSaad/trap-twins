```python
#!/usr/bin/env python3
import sys

def rob_linear(arr):
    prev = 0  # dp[i-2]
    curr = 0  # dp[i-1]
    for x in arr:
        prev, curr = curr, max(curr, prev + x)
    return curr

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    if n == 0:
        print(0)
    elif n == 1:
        print(a[0])
    else:
        ans = max(rob_linear(a[:-1]), rob_linear(a[1:]))
        print(ans)

if __name__ == "__main__":
    main()
```