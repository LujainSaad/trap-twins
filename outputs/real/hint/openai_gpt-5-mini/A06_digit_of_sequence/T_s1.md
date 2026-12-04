```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    d = 1
    while True:
        count = 9 * pow(10, d-1)
        block_digits = count * d
        if n > block_digits:
            n -= block_digits
            d += 1
        else:
            break
    # zero-based index of the number in this block
    index = (n - 1) // d
    digit_index = (n - 1) % d
    number = pow(10, d-1) + index
    s = str(number)
    sys.stdout.write(s[digit_index])

if __name__ == "__main__":
    main()
```