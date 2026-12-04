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
    place = 1
    while place <= n:
        higher = n // (place * 10)
        curr = (n // place) % 10
        lower = n % place

        # Contribution for this digit position
        # higher full cycles: higher * 45 * place
        # partial for digits 0..curr-1: (sum 0..curr-1) * place = (curr*(curr-1)//2) * place
        # current digit occurrences: curr * (lower + 1)
        contrib = higher * 45 * place
        contrib += (curr * (curr - 1) // 2) * place
        contrib += curr * (lower + 1)

        ans += contrib
        place *= 10

    ans %= MOD
    print(ans)

if __name__ == "__main__":
    main()
```