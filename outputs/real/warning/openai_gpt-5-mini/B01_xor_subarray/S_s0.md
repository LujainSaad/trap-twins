```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    # Read n numbers (there may be exactly n tokens left, possibly more but we ignore extras)
    # Ensure at least one number
    first = int(next(it))
    max_ending = first
    max_so_far = first
    for _ in range(n-1):
        try:
            x = int(next(it))
        except StopIteration:
            break
        max_ending = max(x, max_ending + x)
        if max_ending > max_so_far:
            max_so_far = max_ending
    print(max_so_far)

if __name__ == "__main__":
    main()
```