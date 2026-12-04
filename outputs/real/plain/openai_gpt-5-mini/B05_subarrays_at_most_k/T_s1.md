```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    K = data[1]
    a = data[2:2+n]

    left = 0
    cur = 0
    ans = 0
    for right in range(n):
        cur += a[right]
        while left <= right and cur > K:
            cur -= a[left]
            left += 1
        # all subarrays ending at right with start in [left..right] are valid
        ans += (right - left + 1)
    print(ans)

if __name__ == "__main__":
    main()
```