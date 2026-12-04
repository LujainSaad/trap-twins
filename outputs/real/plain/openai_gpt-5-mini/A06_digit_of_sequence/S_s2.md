```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    d = 1
    start = 1
    while True:
        count_numbers = 9 * start
        digits_in_group = count_numbers * d
        if n > digits_in_group:
            n -= digits_in_group
            d += 1
            start *= 10
        else:
            # n is within this group of d-digit numbers starting at 'start'
            index = (n - 1) // d
            digit_index = (n - 1) % d
            number = start + index
            s = str(number)
            print(s[digit_index])
            return

if __name__ == "__main__":
    main()
```