```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    k = 1
    count = 9  # number of k-digit numbers
    # find the digit length k where the nth digit lies
    while n > k * count:
        n -= k * count
        k += 1
        count *= 10
    # zero-based offset within k-digit block
    offset = n - 1
    index = offset // k
    digit_index = offset % k
    start = 10 ** (k - 1)
    number = start + index
    s = str(number)
    sys.stdout.write(s[digit_index])

if __name__ == "__main__":
    main()
```