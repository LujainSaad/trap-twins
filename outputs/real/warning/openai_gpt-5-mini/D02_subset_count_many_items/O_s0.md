```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    MOD = 10**9 + 7
    n = data[0]
    S = data[1]
    arr = data[2:2+n]

    mid = n // 2
    left = arr[:mid]
    right = arr[mid:]

    left_sums = []
    m1 = len(left)
    for mask in range(1 << m1):
        s = 0
        # accumulate
        i = 0
        mm = mask
        while mm:
            if mm & 1:
                s += left[i]
            i += 1
            mm >>= 1
        # remaining bits are zero so no need to check
        left_sums.append(s)

    from collections import Counter
    right_sums = []
    m2 = len(right)
    for mask in range(1 << m2):
        s = 0
        i = 0
        mm = mask
        while mm:
            if mm & 1:
                s += right[i]
            i += 1
            mm >>= 1
        right_sums.append(s)

    cnt_right = Counter(right_sums)

    ans = 0
    for s in left_sums:
        need = S - s
        ans += cnt_right.get(need, 0)
    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```