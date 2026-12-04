```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(map(int, data))
    n = next(it)
    X = next(it)
    s = [next(it) for _ in range(n)]
    ans = 0
    for coin in reversed(s):
        if X == 0:
            break
        take = X // coin
        ans += take
        X -= take * coin
    print(ans)

if __name__ == "__main__":
    main()
```