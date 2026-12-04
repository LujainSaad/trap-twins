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
    power = 1
    while power <= n:
        next_pow = power * 10
        full = n // next_pow
        ans += full * 45 * power

        r = n % next_pow
        # extra contributions from the partial cycle
        # for digits d = 1..9 (d=0 contributes 0)
        for d in range(1, 10):
            # occurrences of digit d at this position in the partial part
            cnt = r - d * power + 1
            if cnt <= 0:
                break
            if cnt > power:
                cnt = power
            ans += d * cnt

        power = next_pow

    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```