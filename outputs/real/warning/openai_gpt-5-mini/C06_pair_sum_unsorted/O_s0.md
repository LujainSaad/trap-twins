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
        if s < K:
            l += 1
        elif s > K:
            r -= 1
        else:
            # s == K
            if a[l] == a[r]:
                m = r - l + 1
                ans += m * (m - 1) // 2
                break
            # count duplicates on left
            cntL = 1
            while l + 1 <= r and a[l + 1] == a[l]:
                cntL += 1
                l += 1
            # count duplicates on right
            cntR = 1
            while r - 1 >= l and a[r - 1] == a[r]:
                cntR += 1
                r -= 1
            ans += cntL * cntR
            l += 1
            r -= 1
    print(ans)

if __name__ == "__main__":
    main()
```