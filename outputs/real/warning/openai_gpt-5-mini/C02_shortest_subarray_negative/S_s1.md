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
    l = 0
    cur = 0
    ans = n+1
    for r in range(n):
        cur += a[r]
        while cur >= K:
            ans = min(ans, r - l + 1)
            cur -= a[l]
            l += 1
    if ans == n+1:
        print(-1)
    else:
        print(ans)

if __name__ == "__main__":
    main()
```