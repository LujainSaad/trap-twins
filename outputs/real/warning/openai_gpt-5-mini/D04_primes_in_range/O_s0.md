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

    sieve = bytearray(n + 1)  # 0 means potentially prime, 1 means composite
    limit = int(n**0.5)
    for i in range(2, limit + 1):
        if sieve[i] == 0:
            start = i * i
            step = i
            count = (n - start) // step + 1
            sieve[start:n + 1:step] = b'\x01' * count

    # Count zeros in indices 2..n (indices 0 and 1 are not primes)
    primes = sieve.count(0) - 2
    print(primes)

if __name__ == "__main__":
    main()
```