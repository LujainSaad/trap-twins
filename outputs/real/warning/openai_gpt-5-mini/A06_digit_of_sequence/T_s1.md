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
        base = 10 ** (d - 1)
        count = 9 * base
        block = count * d
        if n <= block:
            offset = (n - 1) // d
            digit_index = (n - 1) % d
            number = base + offset
            s = str(number)
            sys.stdout.write(s[digit_index])
            return
        n -= block
        d += 1

if __name__ == "__main__":
    main()
```