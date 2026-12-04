```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n, X = data[0], data[1]
    coins = data[2:2+n]
    ans = 0
    rem = X
    for c in reversed(coins):
        if rem <= 0:
            break
        take = rem // c
        ans += take
        rem -= take * c
    print(ans)

if __name__ == "__main__":
    main()
```