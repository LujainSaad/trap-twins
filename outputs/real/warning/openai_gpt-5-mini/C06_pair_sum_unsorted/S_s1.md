```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().strip().split()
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
                m = r - l + 1
                ans += m * (m - 1) // 2
                break
            # count duplicates at left
            cl = 1
            while l + cl < r and a[l + cl] == a[l]:
                cl += 1
            # count duplicates at right
            cr = 1
            while r - cr > l and a[r - cr] == a[r]:
                cr += 1
            ans += cl * cr
            l += cl
            r -= cr
        elif s < K:
            l += 1
        else:
            r -= 1
    print(ans)

if __name__ == "__main__":
    main()
```