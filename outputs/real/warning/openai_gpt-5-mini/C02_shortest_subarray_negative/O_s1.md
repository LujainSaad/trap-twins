```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    K = next(it)
    a = [next(it) for _ in range(n)]
    
    left = 0
    cur = 0
    ans = n + 1
    for right in range(n):
        cur += a[right]
        while cur >= K:
            length = right - left + 1
            if length < ans:
                ans = length
            cur -= a[left]
            left += 1
    if ans <= n:
        print(ans)
    else:
        print(-1)

if __name__ == "__main__":
    main()
```