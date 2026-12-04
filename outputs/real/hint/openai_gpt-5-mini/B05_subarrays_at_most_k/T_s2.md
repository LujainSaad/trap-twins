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

    r = 0
    curr = 0
    ans = 0
    for l in range(n):
        while r < n and curr + a[r] <= K:
            curr += a[r]
            r += 1
        ans += r - l
        if r == l:
            # can't include a[l], move r forward as we will increment l
            r += 1
        else:
            curr -= a[l]
    print(ans)

if __name__ == "__main__":
    main()
```