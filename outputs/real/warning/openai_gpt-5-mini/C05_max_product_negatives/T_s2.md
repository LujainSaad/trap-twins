```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]
    a.sort()
    prod1 = a[0] * a[1]
    prod2 = a[-1] * a[-2]
    print(max(prod1, prod2))

if __name__ == "__main__":
    main()
```