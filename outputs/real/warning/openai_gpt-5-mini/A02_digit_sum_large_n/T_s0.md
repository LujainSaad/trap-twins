```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    ans = 0
    pow10 = 1
    while pow10 <= n:
        next10 = pow10 * 10
        full = n // next10
        r = n % next10

        # sum from full cycles: each cycle contributes 45 * pow10
        term = full * 45 * pow10
        # extra from remainder r (0..r)
        extra = 0
        # d=0 contributes zero so start from 1
        for d in range(1, 10):
            # count of numbers in remainder having digit d at this position
            cnt = r - d * pow10 + 1
            if cnt <= 0:
                continue
            if cnt > pow10:
                cnt = pow10
            extra += d * cnt

        ans += term + extra
        pow10 = next10

    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```