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
        digits = count * k
        if n <= digits:
            break
        n -= digits
        k += 1
    index = (n - 1) // k
    digit_index = (n - 1) % k
    number = (10 ** (k - 1)) + index
    print(str(number)[digit_index])

if __name__ == "__main__":
    main()
```