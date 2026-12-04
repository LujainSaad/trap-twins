```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n, K = data[0], data[1]
    a = data[2:2+n]
    left = 0
    cur = 0
    ans = 0
    for right in range(n):
        cur += a[right]
        while cur > K and left <= right:
            cur -= a[left]
            left += 1
        ans += (right - left + 1)
    print(ans)

if __name__ == "__main__":
    main()
```