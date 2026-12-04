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
    curr = 0
    best = n + 1
    for right in range(n):
        curr += a[right]
        while curr >= K:
            length = right - left + 1
            if length < best:
                best = length
            curr -= a[left]
            left += 1
    if best == n + 1:
        print(-1)
    else:
        print(best)

if __name__ == "__main__":
    main()
```