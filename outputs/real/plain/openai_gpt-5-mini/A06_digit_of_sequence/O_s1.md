```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    k = 1
    start = 1
    while True:
        count = 9 * start  # number of k-digit numbers
        digits = count * k
        if n <= digits:
            offset = (n - 1) // k
            digit_index = (n - 1) % k
            number = start + offset
            s = str(number)
            print(s[digit_index])
            return
        n -= digits
        k += 1
        start *= 10

if __name__ == "__main__":
    main()
```