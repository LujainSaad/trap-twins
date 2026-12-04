```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    if not data:
        return
    n = data[0]
    a = data[1:1+n]
    a.sort()
    # candidate: product of two smallest (possibly both negative) and product of two largest
    prod1 = a[0] * a[1]
    prod2 = a[-1] * a[-2]
    print(prod1 if prod1 > prod2 else prod2)

if __name__ == "__main__":
    main()
```