```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    arr.sort()
    # Best product is either product of two largest or two smallest (both negative)
    prod1 = arr[0] * arr[1]
    prod2 = arr[-1] * arr[-2]
    print(max(prod1, prod2))

if __name__ == "__main__":
    main()
```