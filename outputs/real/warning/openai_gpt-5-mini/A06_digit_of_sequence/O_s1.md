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
        start = 1 if d == 1 else 10**(d-1)
        count = 9 * start  # how many numbers with d digits
        digits = count * d
        if n <= digits:
            # the target is in this block
            idx = (n - 1) // d  # zero-based index of the number in this block
            num = start + idx
            digit_index = (n - 1) % d
            s = str(num)
            print(s[digit_index])
            return
        n -= digits
        d += 1

if __name__ == "__main__":
    main()
```