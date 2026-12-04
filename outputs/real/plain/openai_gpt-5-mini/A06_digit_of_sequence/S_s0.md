```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    digits = 1
    count = 9
    while n > digits * count:
        n -= digits * count
        digits += 1
        count *= 10
    index = (n - 1) // digits
    digit_pos = (n - 1) % digits
    start = 1 if digits == 1 else 10 ** (digits - 1)
    number = start + index
    s = str(number)
    print(s[digit_pos])

if __name__ == "__main__":
    main()
```