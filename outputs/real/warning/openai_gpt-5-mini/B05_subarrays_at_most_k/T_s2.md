```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    l = 0
    s = 0
    ans = 0
    for r in range(n):
        s += a[r]
        while l <= r and s > K:
            s -= a[l]
            l += 1
        ans += (r - l + 1)
    print(ans)

if __name__ == "__main__":
    main()
```