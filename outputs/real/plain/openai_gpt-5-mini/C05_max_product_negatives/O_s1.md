```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    # find two largest values
    if n == 2:
        print(a[0] * a[1])
        return
    # simple way: sort (O(n log n) is fine for n up to 2e5)
    a.sort()
    print(a[-1] * a[-2])

if __name__ == "__main__":
    main()
```