```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    arr = list(map(int, data[1:1+n]))
    # find two largest values
    first = -1
    second = -1
    for x in arr:
        if x >= first:
            second = first
            first = x
        elif x > second:
            second = x
    print(first * second)

if __name__ == "__main__":
    main()
```