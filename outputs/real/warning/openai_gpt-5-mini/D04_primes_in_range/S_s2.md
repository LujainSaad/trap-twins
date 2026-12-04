```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data)
    if n < 2:
        print(0)
        return
    is_prime = bytearray(b'\x01') * (n + 1)
    if n >= 0:
        is_prime[0] = 0
    if n >= 1:
        is_prime[1] = 0
    r = math.isqrt(n)
    for i in range(2, r + 1):
        if is_prime[i]:
            start = i * i
            step = i
            # number of elements to set = ((n - start) // step) + 1
            count = (n - start) // step + 1
            is_prime[start:n+1:step] = b'\x00' * count
    # count primes (bytes with value 1)
    print(is_prime.count(1))

if __name__ == "__main__":
    main()
```