```python
#!/usr/bin/env python3
import sys
from collections import Counter

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    S = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    # split into two halves
    k = n // 2
    left = a[:k]
    right = a[k:]
    sums_left = []
    sums_right = []
    # generate subset sums for left
    L = len(left)
    for mask in range(1 << L):
        s = 0
        # iterate bits
        bm = mask
        i = 0
        while bm:
            if bm & 1:
                s += left[i]
            i += 1
            bm >>= 1
        sums_left.append(s)
    # generate subset sums for right
    R = len(right)
    for mask in range(1 << R):
        s = 0
        bm = mask
        i = 0
        while bm:
            if bm & 1:
                s += right[i]
            i += 1
            bm >>= 1
        sums_right.append(s)
    cnt_right = Counter(sums_right)
    ans = 0
    for s in sums_left:
        need = S - s
        ans += cnt_right.get(need, 0)
    MOD = 10**9 + 7
    print(ans % MOD)

if __name__ == "__main__":
    main()
```