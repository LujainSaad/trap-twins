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
    rem = X
    for c in reversed(coins):
        if rem <= 0:
            break
        cnt = rem // c
        ans += cnt
        rem -= cnt * c
    print(ans)

if __name__ == "__main__":
    main()
```