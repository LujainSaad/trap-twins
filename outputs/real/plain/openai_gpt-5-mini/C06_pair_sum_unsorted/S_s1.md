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
                m = r - l + 1
                ans += m * (m - 1) // 2
                break
            # count duplicates at left and right
            x = a[l]
            cl = 0
            while l <= r and a[l] == x:
                cl += 1
                l += 1
            y = a[r]
            cr = 0
            while r >= l and a[r] == y:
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