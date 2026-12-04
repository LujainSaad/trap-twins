```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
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
                # All elements from l..r equal, choose any pair
                cnt = r - l + 1
                ans += cnt * (cnt - 1) // 2
                break
            # count duplicates at both ends
            lv = a[l]
            rv = a[r]
            cl = 0
            while l <= r and a[l] == lv:
                cl += 1
                l += 1
            cr = 0
            while r >= l and a[r] == rv:
                cr += 1
                r -= 1
            ans += cl * cr
        elif s < K:
            l += 1
        else:
            r -= 1
    print(ans)

if __name__ == "__main__":
    main()
```