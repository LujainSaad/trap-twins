```python
#!/usr/bin/env python3
import sys, math

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    if n < 2:
        print(0)
        return
    sieve = bytearray(b'\x01') * (n + 1)
    sieve[0] = sieve[1] = 0
    limit = int(math.isqrt(n))
    for i in range(2, limit + 1):
        if sieve[i]:
            start = i * i
            step = i
            count = (n - start) // step + 1
            sieve[start:n+1:step] = b'\x00' * count
    print(sum(sieve))

if __name__ == "__main__":
    main()
```