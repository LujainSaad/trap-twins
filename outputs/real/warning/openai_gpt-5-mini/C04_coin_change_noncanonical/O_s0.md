```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    X = int(next(it))
    coins = [int(next(it)) for _ in range(n)]
    # greedy from largest to smallest (valid because each coin divides the next)
    total = 0
    remaining = X
    for c in reversed(coins):
        if remaining <= 0:
            break
        use = remaining // c
        total += use
        remaining -= use * c
    print(total)

if __name__ == "__main__":
    main()
```