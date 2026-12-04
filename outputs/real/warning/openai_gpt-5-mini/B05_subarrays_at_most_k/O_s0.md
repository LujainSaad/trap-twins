```python
#!/usr/bin/env python3
import sys

def count_at_most(a, S):
    if S < 0:
        return 0
    n = len(a)
    left = 0
    cur = 0
    ans = 0
    for right in range(n):
        cur += a[right]
        while cur > S and left <= right:
            cur -= a[left]
            left += 1
        ans += (right - left + 1)
    return ans

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    K = data[1]
    a = data[2:2+n]
    result = count_at_most(a, K) - count_at_most(a, K-1)
    print(result)

if __name__ == "__main__":
    main()
```