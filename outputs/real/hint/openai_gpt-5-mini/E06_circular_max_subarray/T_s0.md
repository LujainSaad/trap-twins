```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    it = iter(data)
    n = int(next(it))
    a = [int(next(it)) for _ in range(n)]

    total = a[0]
    max_ending = a[0]
    max_so_far = a[0]
    min_ending = a[0]
    min_so_far = a[0]

    for x in a[1:]:
        # Kadane for max subarray
        max_ending = x if max_ending < 0 and x > max_ending + x else max_ending + x
        # The above is a bit convoluted; simpler:
        # max_ending = max(x, max_ending + x)
        # but keep it straightforward:
        max_ending = max(x, max_ending)
        max_so_far = max(max_so_far, max_ending)

        # Min subarray
        min_ending = min(x, min_ending + x)
        min_so_far = min(min_so_far, min_ending)

        total += x

    # The previous logic for max_ending was incorrect due to attempt to micro-optimize.
    # Recompute max properly to be safe.
    # (Recompute Kadane cleanly)
    max_ending = max_so_far = a[0]
    for x in a[1:]:
        max_ending = max(x, max_ending + x)
        max_so_far = max(max_so_far, max_ending)

    # Now min_so_far already computed correctly above, but recompute cleanly too to be safe
    min_ending = min_so_far = a[0]
    for x in a[1:]:
        min_ending = min(x, min_ending + x)
        min_so_far = min(min_so_far, min_ending)

    if min_so_far == total:
        print(max_so_far)
    else:
        print(max(max_so_far, total - min_so_far))

if __name__ == "__main__":
    main()
```