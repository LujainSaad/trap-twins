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
        count = 9 * start  # number of d-digit numbers
        block = count * d  # total digits in this block
        if n <= block:
            # within this block
            idx = (n - 1) // d  # 0-based index of the number in this block
            digit_pos = (n - 1) % d  # 0-based within the number
            number = start + idx
            s = str(number)
            print(s[digit_pos])
            return
        n -= block
        d += 1
        start *= 10

if __name__ == "__main__":
    main()
```