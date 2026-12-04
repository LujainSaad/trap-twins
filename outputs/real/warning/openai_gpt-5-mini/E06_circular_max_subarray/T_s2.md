```python
#!/usr/bin/env python3
import sys

def main():
    data = sys.stdin.buffer.read().split()
    if not data:
        return
    n = int(data[0])
    a = list(map(int, data[1:1+n]))
    # Kadane for max subarray (non-empty)
    max_ending = max_so_far = a[0]
    min_ending = min_so_far = a[0]
    total = a[0]
    for x in a[1:]:
        max_ending = x if x > max_ending + x else max_ending + x
        if max_ending > max_so_far:
            max_so_far = max_ending
        min_ending = x if x < min_ending + x else min_ending + x
        if min_ending < min_so_far:
            min_so_far = min_ending
        total += x
    if min_so_far == total:
        ans = max_so_far
    else:
        ans = max(max_so_far, total - min_so_far)
    sys.stdout.write(str(ans))

if __name__ == "__main__":
    main()
```