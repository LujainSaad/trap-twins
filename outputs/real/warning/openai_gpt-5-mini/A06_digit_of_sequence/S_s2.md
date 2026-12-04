```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data)

    d = 1
    start = 1
    count = 9 * start * d  # digits contributed by d-digit numbers

    while n > count:
        n -= count
        d += 1
        start *= 10
        count = 9 * start * d

    # now the desired digit is in the block of d-digit numbers starting at 'start'
    offset = (n - 1) // d
    digit_index = (n - 1) % d
    number = start + offset
    s = str(number)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```