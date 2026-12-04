```python
#!/usr/bin/env python3
import sys
import bisect

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    S = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    n1 = n // 2
    left = a[:n1]
    right = a[n1:]

    sumsL = [0]
    for x in left:
        sumsL += [s + x for s in sumsL]

    sumsR = [0]
    for x in right:
        sumsR += [s + x for s in sumsR]

    sumsR.sort()
    MOD = 10**9 + 7
    ans = 0
    for s in sumsL:
        target = S - s
        lo = bisect.bisect_left(sumsR, target)
        hi = bisect.bisect_right(sumsR, target)
        ans += (hi - lo)
    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```