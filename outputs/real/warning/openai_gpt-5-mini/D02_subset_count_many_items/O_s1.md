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
    MOD = 10**9 + 7

    n1 = n // 2
    n2 = n - n1
    left = a[:n1]
    right = a[n1:]

    cnt_left = Counter()
    # enumerate all subset sums of left half
    for mask in range(1 << n1):
        s = 0
        m = mask
        j = 0
        while m:
            if m & 1:
                s += left[j]
            j += 1
            m >>= 1
        cnt_left[s] += 1

    ans = 0
    # enumerate all subset sums of right half and match
    for mask in range(1 << n2):
        s = 0
        m = mask
        j = 0
        while m:
            if m & 1:
                s += right[j]
            j += 1
            m >>= 1
        need = S - s
        if need in cnt_left:
            ans += cnt_left[need]
    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```