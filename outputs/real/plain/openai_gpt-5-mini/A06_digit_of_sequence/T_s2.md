```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data.split()[0])

    d = 1
    while True:
        count = 9 * (10 ** (d - 1))
        group_digits = count * d
        if n <= group_digits:
            break
        n -= group_digits
        d += 1

    index0 = (n - 1) // d
    digit_index = (n - 1) % d
    first = 10 ** (d - 1)
    num = first + index0
    s = str(num)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```