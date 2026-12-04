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
    # subtract blocks of d-digit numbers
    while n > d * count:
        n -= d * count
        d += 1
        count *= 10
        start *= 10
    # now n is within the block of d-digit numbers starting from 'start'
    offset = (n - 1) // d
    digit_index = (n - 1) % d
    number = start + offset
    s = str(number)
    sys.stdout.write(s[digit_index])

if __name__ == "__main__":
    main()
```