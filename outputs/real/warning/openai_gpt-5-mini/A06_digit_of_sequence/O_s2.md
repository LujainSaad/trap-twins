```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    k = 1
    while True:
        count_numbers = 9 * (10 ** (k - 1))
        block_digits = count_numbers * k
        if n <= block_digits:
            offset = n - 1
            number_index = offset // k
            digit_index = offset % k
            start = 10 ** (k - 1)
            num = start + number_index
            s = str(num)
            sys.stdout.write(s[digit_index] + "\n")
            return
        n -= block_digits
        k += 1

if __name__ == "__main__":
    main()
```