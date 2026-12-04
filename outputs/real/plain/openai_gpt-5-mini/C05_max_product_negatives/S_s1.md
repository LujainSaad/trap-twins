```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    vals = list(map(int, data[1:1+n]))
    # find two largest values
    max1 = -1
    max2 = -1
    for v in vals:
        if v >= max1:
            max2 = max1
            max1 = v
        elif v > max2:
            max2 = v
    print(max1 * max2)

if __name__ == "__main__":
    main()
```