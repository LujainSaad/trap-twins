```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    MOD = 10**9 + 7

    total = 0
    power = 1  # 10^p
    nn = n + 1  # we'll count digits in range 0..n inclusive

    while power <= n:
        next_power = power * 10
        full_cycles = nn // next_power
        r = nn % next_power

        # base contribution from full cycles: each full cycle contributes power occurrences of each digit 0..9
        # sum of digits 1..9 = 45 (0 contributes 0)
        base = full_cycles * power * 45
        total += base

        # remainder part: for digits d=1..9, count extra = max(0, min(power, r - d*power))
        # add d * extra
        if r > 0:
            for d in range(1, 10):
                t = r - d * power
                if t <= 0:
                    break
                extra = t if t < power else power
                total += d * extra

        power = next_power

    print(total % MOD)

if __name__ == "__main__":
    main()
```