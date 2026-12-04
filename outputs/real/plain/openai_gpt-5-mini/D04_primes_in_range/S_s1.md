```python
#!/usr/bin/env python3
import sys
def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data.split()[0])
    if n < 2:
        print(0)
        return
    is_prime = bytearray(b'\x01') * (n + 1)
    is_prime[0:2] = b'\x00\x00'
    import math
    limit = int(math.isqrt(n))
    for p in range(2, limit + 1):
        if is_prime[p]:
            step = p
            start = p * p
            is_prime[start:n+1:step] = b'\x00' * (((n - start) // step) + 1)
    print(is_prime.count(1))

if __name__ == "__main__":
    main()
```