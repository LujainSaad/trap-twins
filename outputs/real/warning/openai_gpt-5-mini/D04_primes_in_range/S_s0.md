```python
#!/usr/bin/env python3
import sys
import math

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    if n < 2:
        print(0)
        return
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0] = 0
    sieve[1] = 0
    r = int(math.isqrt(n))
    for i in range(2, r + 1):
        if sieve[i]:
            start = i * i
            sieve[start:n+1:i] = b'\x00' * ((n - start) // i + 1)
    print(sieve.count(1))

if __name__ == "__main__":
    main()
```