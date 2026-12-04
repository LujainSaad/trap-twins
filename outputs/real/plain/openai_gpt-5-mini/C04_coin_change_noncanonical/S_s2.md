```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    X = data[1]
    s = data[2:2+n]
    total = 0
    remaining = X
    for coin in reversed(s):
        if remaining <= 0:
            break
        use = remaining // coin
        total += use
        remaining -= use * coin
    print(total)

if __name__ == "__main__":
    main()
```