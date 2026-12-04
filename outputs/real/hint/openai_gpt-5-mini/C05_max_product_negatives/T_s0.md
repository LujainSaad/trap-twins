```python
#!/usr/bin/env python3
import sys

def main():
    data = list(map(int, sys.stdin.read().strip().split()))
    if not data:
        return
    n = data[0]
    a = data[1:]
    if n != len(a):
        # In case of extra whitespace or mismatched lines, trim or ignore
        a = a[:n]
    a.sort()
    # Maximum product is either product of two largest or two smallest (negatives)
    prod1 = a[0] * a[1]
    prod2 = a[-1] * a[-2]
    print(max(prod1, prod2))

if __name__ == "__main__":
    main()
```