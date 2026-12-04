```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    K = next(it)
    a = [next(it) for _ in range(n)]
    r = 0
    s = 0
    res = 0
    for l in range(n):
        while r < n and s + a[r] <= K:
            s += a[r]
            r += 1
        res += r - l
        if r == l:
            r += 1
        else:
            s -= a[l]
    print(res)

if __name__ == "__main__":
    main()
```