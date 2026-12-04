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
    ans = 0
    remaining = X
    for c in reversed(coins):
        if remaining <= 0:
            break
        use = remaining // c
        ans += use
        remaining -= use * c
    print(ans)

if __name__ == "__main__":
    main()
```