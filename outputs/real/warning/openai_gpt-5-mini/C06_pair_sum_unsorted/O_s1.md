```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    K = data[1]
    a = data[2:2+n]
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
            if a[l] == a[r]:
                m = r - l + 1
                ans += m * (m - 1) // 2
                break
            cntl = 1
            cntr = 1
            while l + cntl < r and a[l + cntl] == a[l]:
                cntl += 1
            while r - cntr > l and a[r - cntr] == a[r]:
                cntr += 1
            ans += cntl * cntr
            l += cntl
            r -= cntr
    print(ans)

if __name__ == "__main__":
    main()
```