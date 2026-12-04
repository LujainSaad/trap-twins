```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data)
    d = 1
    while True:
        count = 9 * (10 ** (d - 1))
        block = count * d
        if n > block:
            n -= block
            d += 1
            continue
        # inside d-digit numbers
        index = (n - 1) // d  # zero-based index of the number within this block
        digit_index = (n - 1) % d  # position inside the number
        start = 1 if d == 1 else 10 ** (d - 1)
        num = start + index
        s = str(num)
        sys.stdout.write(s[digit_index])
        return

if __name__ == "__main__":
    main()
```