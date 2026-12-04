```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n, K = data[0], data[1]
    a = data[2:]
    r = 0
    curr = 0
    ans = 0
    for l in range(n):
        while r < n and curr + a[r] <= K:
            curr += a[r]
            r += 1
        ans += (r - l)
        if r > l:
            curr -= a[l]
        else:
            # r == l, move both forward (empty window)
            r = l + 1
    print(ans)

if __name__ == "__main__":
    main()
```