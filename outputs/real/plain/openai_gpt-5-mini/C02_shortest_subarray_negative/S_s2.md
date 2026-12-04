```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().split()))
    if not data:
        return
    n, K = data[0], data[1]
    a = data[2:2+n]
    left = 0
    cur = 0
    ans = n + 1
    for right in range(n):
        cur += a[right]
        while cur >= K:
            ans = min(ans, right - left + 1)
            cur -= a[left]
            left += 1
    print(ans if ans <= n else -1)

if __name__ == "__main__":
    main()
```