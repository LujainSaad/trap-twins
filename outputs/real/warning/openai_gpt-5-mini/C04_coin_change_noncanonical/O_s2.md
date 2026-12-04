```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n, X = data[0], data[1]
    coins = data[2:2+n]
    coins.sort(reverse=True)
    cnt = 0
    remaining = X
    for c in coins:
        if remaining <= 0:
            break
        take = remaining // c
        cnt += take
        remaining -= take * c
    print(cnt)

if __name__ == "__main__":
    main()
```