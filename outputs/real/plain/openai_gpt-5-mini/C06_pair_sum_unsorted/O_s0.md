```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    K = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    l = 0
    r = n - 1
    ans = 0
    while l < r:
        s = a[l] + a[r]
        if s == K:
            if a[l] == a[r]:
                cnt = r - l + 1
                ans += cnt * (cnt - 1) // 2
                break
            # count duplicates on left
            lv = a[l]
            lc = 0
            while l <= r and a[l] == lv:
                lc += 1
                l += 1
            # count duplicates on right
            rv = a[r]
            rc = 0
            while r >= l and a[r] == rv:
                rc += 1
                r -= 1
            ans += lc * rc
        elif s < K:
            l += 1
        else:
            r -= 1
    print(ans)

if __name__ == "__main__":
    main()
```