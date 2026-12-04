```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    it = iter(data)
    n = next(it)
    S = next(it)
    a = [next(it) for _ in range(n)]

    MOD = 10**9 + 7

    m = n // 2
    left = a[:m]
    right = a[m:]

    from collections import Counter
    left_cnt = Counter()
    for mask in range(1 << len(left)):
        s = 0
        i = 0
        mm = mask
        while mm:
            if mm & 1:
                s += left[i]
            i += 1
            mm >>= 1
        left_cnt[s] += 1

    right_cnt = Counter()
    for mask in range(1 << len(right)):
        s = 0
        i = 0
        mm = mask
        while mm:
            if mm & 1:
                s += right[i]
            i += 1
            mm >>= 1
        right_cnt[s] += 1

    ans = 0
    for s_left, c_left in left_cnt.items():
        need = S - s_left
        c_right = right_cnt.get(need, 0)
        if c_right:
            ans += c_left * c_right

    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```