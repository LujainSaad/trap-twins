```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    # read numbers; there may be exactly n following tokens
    arr = [int(next(it)) for _ in range(n)]
    # Kadane's algorithm for maximum subarray sum (non-empty)
    max_ending = arr[0]
    max_so_far = arr[0]
    for x in arr[1:]:
        if max_ending + x < x:
            max_ending = x
        else:
            max_ending = max_ending + x
        if max_ending > max_so_far:
            max_so_far = max_ending
    print(max_so_far)

if __name__ == "__main__":
    main()
```