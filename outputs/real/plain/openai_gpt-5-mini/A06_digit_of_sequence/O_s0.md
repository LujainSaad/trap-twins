```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data)
    length = 1
    count = 9
    start = 1
    # find block where n falls
    while n > length * count:
        n -= length * count
        length += 1
        count *= 10
        start *= 10
    # zero-based index of the number in this block
    index = (n - 1) // length
    num = start + index
    digit_index = (n - 1) % length
    s = str(num)
    print(s[digit_index])

if __name__ == "__main__":
    main()
```