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

    if K == 0:
        # Count subarrays consisting entirely of zeros
        ans = 0
        cnt = 0
        for x in a:
            if x == 0:
                cnt += 1
            else:
                if cnt > 0:
                    ans += cnt * (cnt + 1) // 2
                    cnt = 0
        if cnt > 0:
            ans += cnt * (cnt + 1) // 2
        print(ans)
        return

    ans = 0
    s = 0
    r = 0
    for l in range(n):
        # Expand r until sum >= K or r reaches n
        while r < n and s < K:
            s += a[r]
            r += 1
        if s == K:
            # count zeros after r-1
            t = 0
            while r < n and a[r] == 0:
                t += 1
                r += 1
            ans += t + 1
        # Move left pointer
        s -= a[l]
        # If r < l+1, move r to l+1 and reset sum accordingly (shouldn't be needed for K>0)
        if r < l + 1:
            r = l + 1
    print(ans)

if __name__ == "__main__":
    main()
```