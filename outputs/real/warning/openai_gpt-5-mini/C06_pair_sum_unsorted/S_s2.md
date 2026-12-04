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
    left = 0
    right = n - 1
    ans = 0
    while left < right:
        s = a[left] + a[right]
        if s == K:
            if a[left] == a[right]:
                cnt = right - left + 1
                ans += cnt * (cnt - 1) // 2
                break
            # count duplicates at left
            lv = a[left]
            lcount = 0
            while left <= right and a[left] == lv:
                left += 1
                lcount += 1
            # count duplicates at right
            rv = a[right]
            rcount = 0
            while right >= left and a[right] == rv:
                right -= 1
                rcount += 1
            ans += lcount * rcount
        elif s < K:
            left += 1
        else:
            right -= 1
    sys.stdout.write(str(ans) + "\n")

if __name__ == "__main__":
    main()
```