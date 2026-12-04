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
    s = [int(next(it)) for _ in range(n)]
    # Ensure sorted just in case
    s.sort()
    remaining = X
    count = 0
    for coin in reversed(s):
        if remaining <= 0:
            break
        use = remaining // coin
        if use:
            count += use
            remaining -= use * coin
    print(count)

if __name__ == "__main__":
    main()
```