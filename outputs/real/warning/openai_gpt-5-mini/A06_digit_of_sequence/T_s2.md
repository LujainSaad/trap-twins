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
        count = 9 * start
        block = count * k
        if n > block:
            n -= block
            k += 1
            start *= 10
        else:
            index = (n - 1) // k
            digit_index = (n - 1) % k
            number = start + index
            s = str(number)
            print(s[digit_index])
            return

if __name__ == "__main__":
    main()
```