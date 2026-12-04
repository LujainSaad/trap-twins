```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    r = 0
    cur = 0
    ans = 0
    for l in range(n):
        while r < n and cur + a[r] <= K:
            cur += a[r]
            r += 1
        ans += (r - l)
        if r == l:
            # move both pointers if window is empty
            r += 1
        else:
            cur -= a[l]
    print(ans)

if __name__ == "__main__":
    main()
```