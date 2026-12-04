```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    length = 1
    count = 9
    start = 1
    # subtract full groups of digits
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10
    # now the n-th digit is inside this group
    index = (n - 1) // length  # which number offset in this group
    num = start + index
    digit_index = (n - 1) % length
    s = str(num)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```