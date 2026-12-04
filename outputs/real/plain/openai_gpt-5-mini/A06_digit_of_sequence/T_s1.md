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
    # find the digit-length group where the nth digit lies
    while True:
        group_digits = 9 * start * d
        if n > group_digits:
            n -= group_digits
            d += 1
            start *= 10
        else:
            break
    # which number in this group (0-based)
    idx = (n - 1) // d
    number = start + idx
    digit_index = (n - 1) % d
    s = str(number)
    sys.stdout.write(s[digit_index] + "\n")

if __name__ == "__main__":
    main()
```