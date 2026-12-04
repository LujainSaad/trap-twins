```python
#!/usr/bin/env python3
import sys

def last_one_standing(n: int) -> int:
    # For k=2 Josephus problem: result = 2*(n - 2^floor(log2(n))) + 1
    if n == 0:
        return 0
    p = 1 << (n.bit_length() - 1)  # largest power of two <= n
    l = n - p
    return 2 * l + 1

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    print(last_one_standing(n))

if __name__ == "__main__":
    main()
```