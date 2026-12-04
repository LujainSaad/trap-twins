```python
#!/usr/bin/env python3
import sys

MOD = 10**9 + 7

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    S = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    count = 0
    # brute force over all subsets (n <= 20)
    for mask in range(1 << n):
        s = 0
        # sum selected elements
        m = mask
        i = 0
        while m:
            if m & 1:
                s += a[i]
            m >>= 1
            i += 1
            # slight micro-optimization: if s > S and all ai positive we could break,
            # but bits not ordered so can't prune reliably here
        if s == S:
            count += 1
    print(count % MOD)

if __name__ == "__main__":
    main()
```