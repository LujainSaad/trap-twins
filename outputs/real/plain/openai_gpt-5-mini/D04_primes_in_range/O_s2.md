```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    if n < 2:
        print(0)
        return
    is_prime = bytearray(b'\x01') * (n + 1)
    is_prime[0] = 0
    is_prime[1] = 0
    import math
    limit = int(math.isqrt(n))
    for i in range(2, limit + 1):
        if is_prime[i]:
            start = i * i
            step = i
            # number of elements in the slice:
            count = (n - start) // step + 1
            is_prime[start:n+1:step] = b'\x00' * count
    print(is_prime.count(1))

if __name__ == "__main__":
    main()
```