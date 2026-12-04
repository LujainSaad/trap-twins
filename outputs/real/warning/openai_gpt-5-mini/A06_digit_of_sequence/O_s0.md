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
    base = 1
    while True:
        total_digits = count * d
        if n > total_digits:
            n -= total_digits
            d += 1
            count *= 10
            base *= 10
        else:
            index = (n - 1) // d
            num = base + index
            digit_index = (n - 1) % d
            print(str(num)[digit_index])
            return

if __name__ == "__main__":
    main()
```