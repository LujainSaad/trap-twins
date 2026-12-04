```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip()
    if not data:
        return
    n = int(data.split()[0])
    # For Josephus with k=2: write n = 2^m + l (0 <= l < 2^m), answer = 2*l + 1
    m_pow = 1 << (n.bit_length() - 1)
    l = n - m_pow
    ans = 2 * l + 1
    print(ans)

if __name__ == "__main__":
    main()
```