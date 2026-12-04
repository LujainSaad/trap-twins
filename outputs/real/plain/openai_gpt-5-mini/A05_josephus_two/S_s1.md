```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    # For Josephus problem with k=2, solution is:
    # ans = 2*(n - 2^floor(log2(n))) + 1
    highest_power = 1 << (n.bit_length() - 1)
    l = n - highest_power
    ans = 2 * l + 1
    print(ans)

if __name__ == "__main__":
    main()
```