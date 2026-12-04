```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().strip().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    # Kadane for max subarray (non-empty)
    max_ending = max_so_far = a[0]
    for x in a[1:]:
        max_ending = max(x, max_ending + x)
        if max_ending > max_so_far:
            max_so_far = max_ending

    # Kadane for min subarray (non-empty)
    min_ending = min_so_far = a[0]
    for x in a[1:]:
        min_ending = min(x, min_ending + x)
        if min_ending < min_so_far:
            min_so_far = min_ending

    total = sum(a)
    # If all elements are part of min subarray (i.e., min_so_far == total),
    # then taking total - min_so_far would correspond to empty subarray -> invalid.
    if min_so_far == total:
        result = max_so_far
    else:
        result = max(max_so_far, total - min_so_far)

    print(result)

if __name__ == "__main__":
    main()
```