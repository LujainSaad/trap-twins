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
    ans = 0
    r = 0
    curr = 0
    for l in range(n):
        while r < n and curr + a[r] <= K:
            curr += a[r]
            r += 1
        ans += (r - l)
        if r > l:
            curr -= a[l]
        else:
            # r == l, window empty, keep curr == 0 and advance r to l+1? no need
            pass
    print(ans)

if __name__ == "__main__":
    main()
```