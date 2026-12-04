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
    left = 0
    right = n - 1
    ans = 0
    while left < right:
        s = a[left] + a[right]
        if s < K:
            left += 1
        elif s > K:
            right -= 1
        else:
            if a[left] != a[right]:
                lv = a[left]
                rv = a[right]
                cntL = 0
                while left <= right and a[left] == lv:
                    cntL += 1
                    left += 1
                cntR = 0
                while right >= left and a[right] == rv:
                    cntR += 1
                    right -= 1
                ans += cntL * cntR
            else:
                m = right - left + 1
                ans += m * (m - 1) // 2
                break
    print(ans)

if __name__ == "__main__":
    main()
```