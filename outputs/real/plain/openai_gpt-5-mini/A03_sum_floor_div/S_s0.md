```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    n = int(data[0])
    total = 0
    # Simple summation: for each a, count b from 1..floor(n/a)
    for a in range(1, n+1):
        total += n // a
    print(total)

if __name__ == "__main__":
    main()
```