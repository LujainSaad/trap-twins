```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    d = 1
    count = 9
    start = 1
    # find the block of d-digit numbers containing the n-th digit
    while n > d * count:
        n -= d * count
        d += 1
        count *= 10
        start *= 10
    # find the exact number and digit
    index = (n - 1) // d
    digit_index = (n - 1) % d
    number = start + index
    print(str(number)[digit_index])

if __name__ == "__main__":
    main()
```