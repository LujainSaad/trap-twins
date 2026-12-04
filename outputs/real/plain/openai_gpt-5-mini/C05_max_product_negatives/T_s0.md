```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    a.sort()
    # max product is either product of two largest or two smallest
    prod1 = a[0] * a[1]
    prod2 = a[-1] * a[-2]
    print(max(prod1, prod2))

if __name__ == "__main__":
    main()
```