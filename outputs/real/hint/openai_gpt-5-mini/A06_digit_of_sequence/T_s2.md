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
        count = 9 * (10 ** (k - 1))
        group_digits = count * k
        if n > group_digits:
            n -= group_digits
            k += 1
        else:
            break
    # zero-based index of the number within k-digit numbers
    index = (n - 1) // k
    digit_index = (n - 1) % k  # 0-based within the number (from left)
    start = 10 ** (k - 1)
    number = start + index
    s = str(number)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```